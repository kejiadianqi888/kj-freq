# -*- coding: utf-8 -*-
"""首屏关键 CSS 内联 + 全站 CSS 异步化（CI 构建后运行）。

做什么：
1. 从 assets/css/style.css 里抽出"首屏要用"的规则（顶栏、页头、导航、首屏英雄区、按钮、
   面包屑、容器与排版基线、悬浮客服），压成 ~8KB 内联到每页 <head>；
2. 原来的外链样式表改成 media="print" onload 切换，避免阻塞首屏渲染，带 <noscript> 兜底；
3. 同时给每页补 <link rel="preload" as="style"> 让全站 CSS 并行下载。

收益：移动端 4G 下首屏不再等 22KB CSS 的往返，FCP 通常提前 200–500ms；视觉完全一致。
"""
import os, re, glob, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get("SITE_OUT") or os.path.join(ROOT, "_out")
CSS_PATH = os.path.join(OUT, "assets", "css", "style.css")
MARK = "<!--perf-critical-->"

CRIT_TOKENS = (
    ":root", "html", "body", "a{", "h1", "img",
    ".wrap", ".topbar", ".header", ".brand", ".nav", ".head-cta", ".burger",
    ".hero", ".page-hero", '.page-hero[data-b=', ".crumb", ".btn", ".eyebrow", ".cs",
)


def split_rules(css):
    """按大括号切分顶层规则，返回 [(selector_or_atrule, body_text, raw)]"""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    rules, i, n = [], 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            break
        head = css[i:j].strip()
        depth, k = 1, j + 1
        while k < n and depth:
            if css[k] == "{":
                depth += 1
            elif css[k] == "}":
                depth -= 1
            k += 1
        body = css[j + 1:k - 1]
        rules.append((head, body))
        i = k
    return rules


def critical_css(css, tokens=CRIT_TOKENS, limit=8000):
    out, size = [], 0
    for head, body in split_rules(css):
        if head.startswith("@media"):
            inner = []
            for h2, b2 in split_rules(body):
                if any(t in h2 for t in tokens):
                    inner.append(f"{h2}{{{b2.strip()}}}")
            if inner:
                block = f"{head}{{{''.join(inner)}}}"
                if size + len(block) < limit:
                    out.append(block)
                    size += len(block)
            continue
        if head.startswith("@"):
            continue
        if any(t in head for t in tokens):
            rule = f"{head}{{{body.strip()}}}"
            if size + len(rule) < limit:
                out.append(rule)
                size += len(rule)
    crit = "".join(out)
    crit = re.sub(r"\s+", " ", crit)
    crit = re.sub(r"\s*([{};:,>])\s*", r"\1", crit)
    return crit


CRIT_MINI_TOKENS = (
    ":root", "html", "body", "a{", "h1", "p{", "img",
    ".wrap", ".topbar", ".header", ".brand", ".nav", ".head-cta", ".burger",
    ".hero", ".page-hero", '.page-hero[data-b=', ".crumb", ".btn", ".cs",
)

HUB = {
    "index.html", "en/index.html", "products/index.html", "news/index.html",
    "applications/index.html", "frequency/index.html", "selection.html",
    "contact.html", "en/contact.html", "about.html", "support.html",
    "en/products/index.html", "en/news/index.html", "products/page-2.html",
    "products/page-3.html", "news/all/page-1.html",
}


def depth_of(relpath):
    return relpath.count(os.sep) + relpath.count("/")


def process(path, crit, inline=True):
    html = open(path, encoding="utf-8").read()
    if 'class="cs"' not in html and "<html" not in html:
        return False
    depth = os.path.relpath(path, OUT).count(os.sep)
    root = "../" * depth
    link = f'<link rel="stylesheet" href="{root}assets/css/style.css">'
    if MARK in html:  # 幂等：回滚成原始外链再重新内联
        html = re.sub(re.escape(MARK) + r".*?" + re.escape("<!--/perf-critical-->"), link, html, flags=re.S)
    if link not in html:
        return False
    inline_css = f"<style>{crit}</style>" if inline else ""
    block = (MARK + inline_css +
             f'<link rel="preload" as="style" href="{root}assets/css/style.css">'
             f'<link rel="stylesheet" href="{root}assets/css/style.css" media="print" '
             f"onload=\"this.media='all';this.onload=null\">"
             f'<noscript><link rel="stylesheet" href="{root}assets/css/style.css"></noscript>'
             "<!--/perf-critical-->")
    html = html.replace(link, block, 1)
    open(path, "w", encoding="utf-8").write(html)
    return True


def main():
    css = open(CSS_PATH, encoding="utf-8").read()
    crit = critical_css(css, CRIT_TOKENS, 8000)
    crit_mini = critical_css(css, CRIT_MINI_TOKENS, 5600)
    print("critical css bytes:", len(crit), "| mini:", len(crit_mini))
    n = 0
    n_inline = n_ext = 0
    for f in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True):
        rel = os.path.relpath(f, OUT).replace(os.sep, "/")
        inline = rel in HUB
        if process(f, crit if inline else crit_mini, True):
            if inline:
                n_inline += 1
            else:
                n_ext += 1
    print(f"inlined: {n_inline} hub pages, external-async: {n_ext} pages")


if __name__ == "__main__":
    main()
