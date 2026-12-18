# -*- coding: utf-8 -*-
"""Minimal pure-white A4 cover for the derivative book."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets_deriv" / "cover" / "cover.png"


def make_cover(stats):
    OUT.parent.mkdir(parents=True, exist_ok=True)
    html = f"""
<!doctype html><html><head><meta charset="utf-8">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1240px;height:1754px;background:#FFFFFF;font-family:"Microsoft YaHei","SimHei",sans-serif;color:#1E3A5F;overflow:hidden}}
.page{{position:relative;width:1240px;height:1754px;background:#FFFFFF;}}
.top{{position:absolute;left:84px;right:84px;top:72px;display:flex;justify-content:space-between;font-size:17px;letter-spacing:3px;color:#5F6B76}}
.rule{{position:absolute;left:84px;right:84px;top:116px;height:1.5px;background:#B04A3A}}
.title{{position:absolute;left:80px;top:340px;font-size:132px;line-height:1.08;font-weight:800;letter-spacing:4px;color:#1E3A5F}}
.subtitle{{position:absolute;left:86px;top:520px;font-size:58px;line-height:1.1;font-weight:500;letter-spacing:14px;color:#B04A3A}}
.line{{position:absolute;left:86px;top:640px;width:180px;height:2px;background:#102A43}}
.meta{{position:absolute;left:86px;top:700px;font-size:23px;line-height:1.95;letter-spacing:1px;color:#2F4F73}}
.bottom{{position:absolute;left:84px;right:84px;bottom:72px;display:flex;justify-content:space-between;font-size:16px;letter-spacing:2px;color:#5F6B76}}
</style></head><body><div class="page">
  <div class="top"><div>高考数学全国卷真题研究</div><div>2022 — 2026</div></div>
  <div class="rule"></div>
  <div class="title">函数与导数</div>
  <div class="subtitle">多解精析</div>
  <div class="line"></div>
  <div class="meta">
    {stats['n_papers']} 套全国卷　·　{stats['n_occurrences']} 个卷面题次　·　{stats['n_questions']} 道去重真题<br>
    {stats['n_methods_blocks']} 条求解路径　·　{stats['n_figures']} 幅精确图像
  </div>
  <div class="bottom"><div>study-materials</div><div>函数与导数 · 2022—2026</div></div>
</div></body></html>"""
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": 1240, "height": 1754}, device_scale_factor=2)
        page.set_content(html, wait_until="load")
        page.screenshot(path=str(OUT), full_page=False)
        b.close()
    return OUT
