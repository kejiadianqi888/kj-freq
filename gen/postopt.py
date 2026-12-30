# -*- coding: utf-8 -*-
"""构建后处理：为每页插入首屏图片 preload，压缩无用属性（幂等）。"""
import os, re, glob

ROOT = os.environ.get("SITE_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
MARK = "<!--perf-preload-->"


def root_prefix(html_path):
    rel = os.path.relpath(html_path, ROOT).replace("\\", "/")
    depth = rel.count("/")
    return "../" * depth


def banner_of(html):
    m = re.search(r'class="page-hero[^"]*"\s*data-b="([^"]+)"', html)
    if m:
        return m.group(1)
    m = re.search(r'<div class="slide on">\s*<img[^>]*assets/img/banners/([^"\s]+)', html)
    if m:
        return m.group(1)
    return None




def append_css():
    path = os.path.join(ROOT, "assets", "css", "style.css")
    css = open(path, encoding="utf-8").read()
    mark = "/* perf: hero-img */"
    if mark in css:
        css = css.split(mark)[0].rstrip() + "\n"
    banners = sorted({os.path.basename(f) for f in glob.glob(os.path.join(ROOT, "assets/img/banners/*.webp"))
                      if not f.endswith("-m.webp")})
    desk = "\n".join('.page-hero[data-b="%s"]{background-image:url("../img/banners/%s")}' % (b, b) for b in banners)
    mob = "\n  ".join('.page-hero[data-b="%s"]{background-image:url("../img/banners/%s")}' % (b, b[:-5] + "-m.webp") for b in banners)
    block = mark + """
/* 窄屏头部防溢出 */
@media (max-width:1500px){
  .head-phone{display:none}
  .nav>li>a{padding:26px 9px;font-size:14.5px}
  .header .wrap{gap:8px}
  .head-cta{flex-shrink:0}
}
/* AI/GEO：要点速览块（speakable 选择器 .kf-tldr） */
.kf-tldr{background:#f2f9ff;border:1px solid #d8ecfb;border-left:4px solid var(--cyan);border-radius:12px;padding:16px 20px;margin:18px 0 24px}
.kf-tldr b{display:block;color:var(--navy);font-size:14px;letter-spacing:.06em;margin-bottom:6px}
.kf-tldr ul{margin:0;padding-left:18px}
.kf-tldr li{font-size:14.5px;margin-bottom:4px}
/* 离屏区块延迟渲染，减少首屏资源与合成开销 */
.sec{content-visibility:auto;contain-intrinsic-size:auto 900px}
.hero,.page-hero{content-visibility:visible}
/* 首屏轮播图 */
.hero .slide img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
/* 场景卡背景图 */
.app-card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0}
.app-card::after{z-index:1}
/* 页面头部横幅：桌面 / 移动分图 */
""" + desk + """
@media (max-width:720px){
  """ + mob + """
  .head-cta{display:flex;gap:8px}
  .head-cta .btn-primary{display:none}
  .header .wrap{height:66px}
  .p-media{aspect-ratio:4/3;padding:6px}
  .brand img{height:34px}
  .brand .bt span{max-width:190px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .brand .bt b{font-size:17px}
  .hero::after{background:linear-gradient(180deg,rgba(6,26,50,.94),rgba(8,42,80,.86))}
  .hero{padding:0}
  .prose h2{font-size:21px;margin:30px 0 12px}
  .prose table{font-size:13px}
  .side-card,.side-cta,.form-band{border-radius:14px}
  .sec-head p,.prose li{font-size:14.5px}
  .drawer .g-list a{padding:11px 0}
  .cs-item{width:46px;height:46px}
  .page-hero{padding:66px 0 48px}
  .page-hero p{font-size:14.5px}
}

@media (max-width:430px){
  .header .wrap{padding:0 14px;gap:6px}
  .brand img{height:32px;width:auto}
  .brand .bt span{display:none}
  .brand .bt b{font-size:15.5px}
  .head-cta{gap:6px}
  .head-cta .btn-primary{display:none}
  .burger{width:38px;height:38px;flex-shrink:0}
  .wrap{padding:0 14px}
}
"""

    open(path, "w", encoding="utf-8").write(css + block)
    print("CSS 性能块已写入，%d 张横幅" % len(banners))


def main():
    n = 0
    d = 0
    for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        html = open(f, encoding="utf-8").read()
        if MARK in html:
            html = re.sub(re.escape(MARK) + r".*?" + re.escape("<!--/perf-preload-->"), "", html, flags=re.S)
        b = banner_of(html)
        if not b or "</head>" not in html:
            continue
        r = root_prefix(f)
        m = b[:-5] + "-m.webp"
        tag = (MARK +
               '<link rel="preload" as="image" href="%sassets/img/banners/%s" '
               'imagesrcset="%sassets/img/banners/%s 900w, %sassets/img/banners/%s 1600w" '
               'imagesizes="100vw" fetchpriority="high">' % (r, b, r, m, r, b) +
               "<!--/perf-preload-->")
        html = html.replace("</head>", tag + "\n</head>", 1)
        # 非首屏脚本统一 defer，避免阻塞首屏解析
        if 'assets/js/lang.js">' in html and 'assets/js/lang.js" defer' not in html:
            html = html.replace('assets/js/lang.js">', 'assets/js/lang.js" defer>')
            d += 1
        open(f, "w", encoding="utf-8").write(html)
        n += 1
    append_css()
    print("已为 %d 个页面插入首屏图片 preload；%d 个页面脚本改为 defer" % (n, d))


if __name__ == "__main__":
    main()
