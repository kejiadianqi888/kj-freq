# -*- coding: utf-8 -*-
"""图片瘦身 + 移动端适配资源 + 性能样式块（幂等，可重复运行）。"""
import os, glob
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
IMG = os.path.join(ROOT, "assets", "img")


def save(im, path, q=72, method=6):
    im = im.convert("RGBA") if im.mode in ("P", "LA") else im
    if "A" in im.getbands():
        im.save(path, "WEBP", quality=q, method=method, alpha_quality=90)
    else:
        im.convert("RGB").save(path, "WEBP", quality=q, method=method)


def resize(im, w):
    if im.width > w:
        h = round(im.height * w / im.width)
        return im.resize((w, h), Image.LANCZOS)
    return im


def main():
    total_before = total_after = 0

    # banners: 1600 宽桌面版 + 900 宽移动版
    for f in sorted(glob.glob(os.path.join(IMG, "banners", "*.webp"))):
        if f.endswith("-m.webp"):
            continue
        b = os.path.getsize(f)
        im = Image.open(f)
        resize(im, 1600)
        save(im, f, 68)
        m = resize(Image.open(f), 900)
        mp = f[:-5] + "-m.webp"
        save(m, mp, 70)
        total_before += b
        total_after += os.path.getsize(f) + os.path.getsize(mp)

    # gallery: 最长边 1100
    for f in sorted(glob.glob(os.path.join(IMG, "gallery", "*.webp"))):
        b = os.path.getsize(f)
        im = Image.open(f)
        if im.width > 1100:
            im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
        save(im, f, 70)
        total_before += b
        total_after += os.path.getsize(f)

    # products: 1000 宽
    for f in sorted(glob.glob(os.path.join(IMG, "products", "*.webp"))):
        b = os.path.getsize(f)
        im = resize(Image.open(f), 1000)
        save(im, f, 74)
        total_before += b
        total_after += os.path.getsize(f)

    # logo -> webp（2 倍屏）+ favicon png
    logo = Image.open(os.path.join(IMG, "logo.png"))
    lg = logo.resize((round(logo.width * 80 / logo.height), 80), Image.LANCZOS)
    save(lg.convert("RGBA"), os.path.join(IMG, "logo.webp"), 90)
    fav = logo.resize((64, round(logo.height * 64 / logo.width)), Image.LANCZOS)
    fav.save(os.path.join(IMG, "favicon.png"), "PNG", optimize=True)

    # 微信二维码 -> webp
    qr = Image.open(os.path.join(IMG, "wechat-qr.jpg")).convert("RGB")
    qr = resize(qr, 400)
    qr.save(os.path.join(IMG, "wechat-qr.webp"), "WEBP", quality=80, method=6)

    print("图片优化：%.2f MB -> %.2f MB" % (total_before / 1048576, total_after / 1048576))
    print("logo.webp %dKB / favicon.png %dKB / qr.webp %dKB" % (
        os.path.getsize(os.path.join(IMG, "logo.webp")) // 1024,
        os.path.getsize(os.path.join(IMG, "favicon.png")) // 1024,
        os.path.getsize(os.path.join(IMG, "wechat-qr.webp")) // 1024))

    print("图片优化完成（样式块由 postopt.py 负责）")


if __name__ == "__main__":
    main()
