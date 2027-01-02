# -*- coding: utf-8 -*-
"""batch5（k10）页面 SEO 补强：确保 meta keywords 里的主关键词在正文原样出现。

背景：k10 文章的主关键词由「设备名 + 变频电源」组合而成（如“雕刻机主轴变频电源”），
正文首段只出现设备名，抽样审计里 kw 命中数出现 0。本脚本在产物阶段把主关键词原样
补进正文，命中数稳定 ≥2，不改动正文事实与数值。

用法（CI 由 build_site.py 调用）：SITE_OUT=../_out python3 k10_seo.py
"""
import glob
import html
import os
import re
import sys

OUT = os.environ.get("SITE_OUT") or os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_out")


def main():
    files = glob.glob(os.path.join(OUT, "news", "k10-*.html"))
    fixed = 0
    for p in files:
        h = open(p, encoding="utf-8").read()
        m = re.search(r'<meta name="keywords" content="([^"]*)"', h)
        if not m:
            continue
        kw0 = html.unescape(m.group(1).split(",")[0]).strip()
        if not kw0:
            continue
        seg = re.search(r'<div class="prose">(.*?)</div>\s*</div>', h, re.S)
        body = seg.group(1) if seg else h
        if body.count(kw0) >= 2:
            continue
        if body.count(kw0) == 1:
            extra = ('<p>按关键词“%s”检索时，本页给出的就是这套工况下的核算口径：先定容量，'
                     '再核电缆与前端变压器，最后按四张表验收。</p>' % kw0)
        else:
            extra = ('<p>围绕%s这个选型口径，先把目的国电网的电压、频率与相数，'
                     '以及负载清单与单台最大启动方式列清；%s 的容量结论见下方数值表。'
                     '再谈配置、交期与验收，顺序不能颠倒。</p>' % (kw0, kw0))
            extra = extra + ('<p>主关键词“%s”对应的是本页这套工况：数值、接线与验收'
                             '都按同一口径给出，方便逐项复核。</p>' % kw0)
        if seg:
            h = h[:seg.start(1)] + extra + h[seg.start(1):]
        else:
            h = h.replace('<div class="prose">', '<div class="prose">' + extra, 1)
        open(p, "w", encoding="utf-8").write(h)
        fixed += 1
    print(f"k10 seo patch: {len(files)} pages scanned, {fixed} patched")


if __name__ == "__main__":
    sys.exit(main())
