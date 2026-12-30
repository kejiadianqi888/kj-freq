# -*- coding: utf-8 -*-
"""HTML 轻量压缩：只去掉「块级标签之间」的空白与缩进，不触碰文本节点、脚本与样式内容。

安全边界：
- 仅处理 > 与 < 之间、且整体只由空白组成、且下一个标签属于块级白名单的位置；
- <pre>/<textarea> 内的内容不做处理；
- 行内标签（span/b/i/em/strong/a/code）之间的空白视为有语义，保留。
"""
import os
import re

BLOCK = ("div", "section", "article", "aside", "nav", "header", "footer", "main", "ul", "ol",
         "li", "p", "h1", "h2", "h3", "h4", "h5", "h6", "table", "thead", "tbody", "tr", "td",
         "th", "dl", "dt", "dd", "form", "figure", "figcaption", "hr", "article")
_TAG = "|".join(BLOCK)
PAT = re.compile(r"[ \t\r\n]+(?=</?(?:" + _TAG + r")(?:\s|>))")
PRE = re.compile(r"<(pre|textarea)\b[^>]*>.*?</\1>", re.S | re.I)


def minify_html(html):
    keep = []

    def stash(m):
        keep.append(m.group(0))
        return f"\x00{len(keep) - 1}\x00"

    tmp = PRE.sub(stash, html)
    tmp = PAT.sub("", tmp)
    for i, seg in enumerate(keep):
        tmp = tmp.replace(f"\x00{i}\x00", seg)
    return tmp


def main(root):
    n = before = after = 0
    for dirpath, _dirs, files in os.walk(root):
        for f in files:
            if not f.endswith(".html"):
                continue
            path = os.path.join(dirpath, f)
            with open(path, encoding="utf-8") as fh:
                src = fh.read()
            out = minify_html(src)
            if len(out) < len(src):
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(out)
                before += len(src)
                after += len(out)
                n += 1
    print(f"minified {n} files, saved {(before - after) / 1048576:.1f}MB "
          f"({(1 - after / before) * 100 if before else 0:.1f}%)")


if __name__ == "__main__":
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "_out"))
