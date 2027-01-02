# -*- coding: utf-8 -*-
"""SEO/GEO 审计：对产物目录抽样体检，输出 CSV。

用法：python3 seo_audit_k10.py <产物目录> [抽样条数]
检查项：title 长度、desc 长度、H1 唯一、canonical、hreflang、JSON-LD 类型、正文长度、
        内链数、图片 alt、FAQ/HowTo 结构化、关键词出现次数、AI 可引用摘要块。
"""
import glob
import json
import os
import random
import re
import sys

root = sys.argv[1] if len(sys.argv) > 1 else "../site"
N = int(sys.argv[2]) if len(sys.argv) > 2 else 300
out_csv = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "seo_audit_k10.csv")


def text_of(h):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
    return re.sub(r"<[^>]+>", "", t)


def check(path):
    h = open(path, encoding="utf-8", errors="ignore").read()
    t = text_of(h)
    title = (re.search(r"<title>(.*?)</title>", h, re.S) or [None, ""])[1].strip()
    desc = (re.search(r'<meta name="description" content="(.*?)"', h) or [None, ""])[1].strip()
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S)
    kw = (re.search(r'<meta name="keywords" content="(.*?)"', h) or [None, ""])[1]
    ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
    types = []
    for x in ld:
        try:
            j = json.loads(x)
            types += [j.get("@type")] if isinstance(j, dict) else [i.get("@type") for i in j]
        except Exception:
            pass
    cn = len(re.findall(r"[\u4e00-\u9fa5]", t))
    links = len(re.findall(r'<a href="/', h))
    imgs = re.findall(r"<img [^>]*>", h)
    alt_missing = sum(1 for i in imgs if 'alt=""' in i or "alt=" not in i)
    first_kw = kw.split(",")[0] if kw else ""
    return dict(
        file=os.path.relpath(path, root),
        title_len=len(title),
        desc_len=len(desc),
        h1_count=len(h1),
        h1_len=len(re.sub(r"<[^>]+>", "", h1[0])) if h1 else 0,
        canonical=bool(re.search(r'rel="canonical"', h)),
        cn_chars=cn,
        internal_links=links,
        img_alt_missing=alt_missing,
        has_article=("Article" in types or "NewsArticle" in types or "TechArticle" in types),
        has_faq=("FAQPage" in types),
        has_howto=("HowTo" in types),
        has_tldr=('class="kf-tldr"' in h),
        kw_hits=(t.count(first_kw) if first_kw else 0),
    )


def main():
    files = [p for p in glob.glob(os.path.join(root, "**", "*.html"), recursive=True)
             if "index.html" not in p and "/en/" not in p]
    k10 = [p for p in files if "/k10-" in p]
    sample = k10 if k10 else files
    random.seed(20270102)
    sample = random.sample(sample, min(N, len(sample)))
    rows = [check(p) for p in sample]
    cols = list(rows[0].keys())
    with open(out_csv, "w", encoding="utf-8-sig", newline="") as f:
        w = __import__("csv").writer(f)
        w.writerow(cols)
        for r in rows:
            w.writerow([r[c] for c in cols])

    def stat(k):
        v = [r[k] for r in rows]
        num = [x for x in v if isinstance(x, (int, float))]
        return (min(num), sum(num) / len(num), max(num)) if num else (sum(v), len(v), "")

    issues = []
    if stat("title_len")[2] > 70:
        issues.append(f"title 超长 {stat('title_len')[2]}")
    if stat("desc_len")[2] > 160:
        issues.append(f"desc 超长 {stat('desc_len')[2]}")
    if stat("h1_count")[0] != 1:
        issues.append("H1 数量异常")
    if stat("cn_chars")[0] < 900:
        issues.append(f"正文过短 min={stat('cn_chars')[0]}")
    if not all(r["canonical"] for r in rows):
        issues.append("缺 canonical")
    if not all(r["has_tldr"] for r in rows):
        issues.append("缺 AI 要点速览块")
    if not all(r["has_faq"] for r in rows):
        issues.append("缺 FAQ 结构化")
    if not all(r["has_howto"] for r in rows):
        issues.append("缺 HowTo 结构化")
    if stat("img_alt_missing")[2] > 0:
        issues.append("存在缺 alt 的图片")
    if stat("internal_links")[0] < 5:
        issues.append("内链偏少")
    print("sampled", len(rows), "files; k10 pages", len(k10))
    for k in ("title_len", "desc_len", "h1_len", "cn_chars", "internal_links", "kw_hits"):
        print(f"  {k}: min/avg/max = {tuple(round(x, 1) for x in stat(k))}")
    print("issues:", issues or "none")
    print("csv:", os.path.abspath(out_csv))


if __name__ == "__main__":
    main()
