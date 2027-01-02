# -*- coding: utf-8 -*-
"""CI 构建入口：从仓库源码生成整站到 _out 目录。

用法（仓库根目录）：
    python3 gen/build_site.py
产物：./_out（供 upload-pages-artifact 上传）
"""
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEN = os.path.join(ROOT, "gen")
OUT = os.path.join(ROOT, "_out")

STATIC_FILES = ["CNAME", "ai.txt", "geo.json", "indexnow_key.txt", "llms-full.txt",
                "llms.txt", "robots.txt", "BingSiteAuth.xml",
                "6ab94e11b2e51f7bcccde77dc118d470.txt"]
STATIC_DIRS = ["assets"]


def run(script):
    env = dict(os.environ, SITE_OUT=OUT)
    print(f"==> {script}", flush=True)
    subprocess.run([sys.executable, os.path.join(GEN, script)], cwd=GEN, env=env, check=True)


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT, exist_ok=True)
    for d in STATIC_DIRS:
        src = os.path.join(ROOT, d)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(OUT, d))
    for f in STATIC_FILES:
        src = os.path.join(ROOT, f)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(OUT, f))
    for script in ("build.py", "gen_publish.py"):
        run(script)
    if os.path.isfile(os.path.join(GEN, "postopt.py")):
        run("postopt.py")
    if os.path.isfile(os.path.join(GEN, "perf_inline.py")):
        run("perf_inline.py")
    if os.path.isfile(os.path.join(GEN, "k10_seo.py")):
        run("k10_seo.py")
    if os.path.isfile(os.path.join(GEN, "html_min.py")):
        run("html_min.py")
    n = sum(len(f) for _, _, f in os.walk(OUT))
    print("built files:", n, flush=True)


if __name__ == "__main__":
    main()
