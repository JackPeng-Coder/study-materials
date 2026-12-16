# -*- coding: utf-8 -*-
"""Generate the A4 cover PNG for the derivative book with Chromium (Playwright)."""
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
body{{width:1240px;height:1754px;background:#F7F3EA;font-family:"Microsoft YaHei","SimHei",sans-serif;color:#102A43;overflow:hidden}}
.page{{position:relative;width:1240px;height:1754px;background:
 radial-gradient(circle at 86% 22%, rgba(15,118,110,.10), transparent 36%),
 radial-gradient(circle at 8% 82%, rgba(180,83,9,.08), transparent 38%),
 #F7F3EA;}}
.topbar{{position:absolute;top:0;left:0;width:100%;height:64px;background:#102A43;color:#F8FAFC;display:flex;align-items:center;justify-content:space-between;padding:0 64px;font-size:17px;letter-spacing:3px}}
.topbar .right{{color:#9FE3D8;font-family:Georgia,serif;letter-spacing:2px}}
.rule{{position:absolute;left:64px;top:118px;width:56px;height:6px;background:#D97706}}
.kicker{{position:absolute;left:64px;top:140px;font-size:22px;letter-spacing:5px;color:#0F766E;font-weight:700}}
.title{{position:absolute;left:58px;top:208px;font-size:132px;line-height:1.02;font-weight:900;letter-spacing:2px;color:#102A43}}
.title .accent{{color:#0F766E}}
.subtitle-big{{position:absolute;left:64px;top:372px;font-size:86px;line-height:1.1;font-weight:900;letter-spacing:10px;color:#B45309}}
.underline{{position:absolute;left:66px;top:484px;width:452px;height:9px;background:linear-gradient(90deg,#D97706 0%,#F2C66D 100%);border-radius:5px}}
.sub{{position:absolute;left:66px;top:566px;font-size:23px;letter-spacing:1.4px;color:#334E68;font-weight:500}}
.sub b{{color:#0F766E}}
.art{{position:absolute;right:22px;top:150px;width:430px;height:430px;opacity:.98}}
.chips{{position:absolute;left:64px;top:648px;display:flex;gap:12px}}
.chip{{padding:10px 16px;border:1.5px solid #BCCCDC;border-radius:999px;font-size:17px;color:#334E68;background:rgba(255,255,255,.55);letter-spacing:.5px}}
.chip b{{color:#0F766E}}
.stats{{position:absolute;left:64px;top:872px;width:1112px;display:flex;gap:16px}}
.card{{flex:1;background:#FFFFFF;border-radius:18px;padding:22px 18px 18px;box-shadow:0 10px 28px rgba(16,42,67,.08);border-top:5px solid #0F766E}}
.card:nth-child(2){{border-top-color:#D97706}} .card:nth-child(3){{border-top-color:#3B5BDB}}
.card:nth-child(4){{border-top-color:#C8553D}} .card:nth-child(5){{border-top-color:#7C3AED}}
.num{{font-family:Georgia,"Times New Roman",serif;font-size:54px;font-weight:700;color:#102A43;line-height:1}}
.lab{{font-size:20px;font-weight:700;margin-top:10px;color:#102A43;letter-spacing:1px}}
.desc{{font-size:13px;color:#6B7280;margin-top:6px;line-height:1.45}}
.quote{{position:absolute;left:64px;top:1170px;width:1080px;border-left:6px solid #D97706;padding-left:26px}}
.quote .q{{font-size:31px;line-height:1.55;color:#102A43;font-weight:700;letter-spacing:1px}}
.quote .s{{font-size:19px;color:#52606D;margin-top:14px;letter-spacing:1px}}
.feature{{position:absolute;left:64px;top:1430px;width:1112px;display:flex;gap:10px;font-size:16px;color:#334E68}}
.feature div{{background:rgba(15,118,110,.08);padding:9px 13px;border-radius:10px}}
.foot{{position:absolute;left:0;bottom:0;width:100%;height:84px;background:#102A43;color:#D9E2EC;display:flex;align-items:center;justify-content:space-between;padding:0 64px;font-size:18px;letter-spacing:2px}}
.foot .brand{{font-family:Georgia,serif;color:#9FE3D8;letter-spacing:1.5px}}
</style></head><body><div class="page">
  <div class="topbar"><div>STUDY MATERIALS　/　高考数学真题研究</div><div class="right">2022 — 2026</div></div>
  <div class="rule"></div>
  <div class="kicker">近五年高考数学 · 全国卷 · 一题多解</div>
  <div class="title">函数<span class="accent">导数</span></div>
  <div class="subtitle-big">多解精析</div>
  <div class="underline"></div>
  <div class="sub">20 套全国卷　·　逐题精确作图　·　双栏多解　·　题目与方法双索引</div>
  <div class="chips">
    <div class="chip"><b>切线</b> · 公切线</div>
    <div class="chip"><b>单调性</b> · 极值</div>
    <div class="chip"><b>零点</b> · 隐零点</div>
    <div class="chip"><b>同构</b> · 放缩</div>
  </div>

  <svg class="art" viewBox="0 0 560 560" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
        <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#CBD5E1" stroke-width="1" opacity=".55"/>
      </pattern>
      <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 0 L 10 5 L 0 10 z" fill="#52606D"/>
      </marker>
      <linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#0F766E" stop-opacity=".26"/>
        <stop offset="100%" stop-color="#0F766E" stop-opacity=".02"/>
      </linearGradient>
    </defs>
    <rect x="20" y="20" width="520" height="520" rx="26" fill="rgba(255,255,255,.62)" stroke="#D9E2EC"/>
    <rect x="20" y="20" width="520" height="520" rx="26" fill="url(#grid)"/>
    <line x1="52" y1="300" x2="526" y2="300" stroke="#52606D" stroke-width="2.2" marker-end="url(#arrow)"/>
    <line x1="270" y1="512" x2="270" y2="56" stroke="#52606D" stroke-width="2.2" marker-end="url(#arrow)"/>
    <text x="504" y="326" font-size="19" fill="#52606D" font-style="italic">x</text>
    <text x="286" y="72" font-size="19" fill="#52606D" font-style="italic">y</text>
    <text x="246" y="326" font-size="18" fill="#52606D" font-style="italic">O</text>
    <!-- shaded integral area under cubic between local min and max -->
    <path d="M 96 300 C 140 300 160 205 270 205 C 340 205 400 255 444 300 L 444 300 L 96 300 Z" fill="url(#area)" opacity=".0"/>
    <!-- cubic-like curve -->
    <path d="M 46 118 C 138 118 172 300 238 300 C 300 300 328 388 470 388" fill="none" stroke="#C8553D" stroke-width="5" stroke-linecap="round"/>
    <!-- tangent line at upper bump -->
    <line x1="72" y1="246" x2="420" y2="80" stroke="#D97706" stroke-width="4" opacity=".95"/>
    <!-- dashed guide lines -->
    <line x1="270" y1="205" x2="270" y2="300" stroke="#94A3B8" stroke-width="1.8" stroke-dasharray="6 6"/>
    <line x1="238" y1="300" x2="238" y2="300" stroke="#94A3B8"/>
    <!-- points -->
    <circle cx="238" cy="300" r="8" fill="#0F766E"/>
    <circle cx="300" cy="332" r="8" fill="#3B5BDB"/>
    <circle cx="140" cy="208" r="9" fill="#C8553D"/>
    <circle cx="360" cy="352" r="9" fill="#C8553D"/>
    <text x="196" y="330" font-size="18" fill="#0F766E" font-style="italic">O</text>
    <text x="156" y="190" font-size="18" fill="#C8553D" font-weight="bold">极大</text>
    <text x="372" y="386" font-size="18" fill="#C8553D" font-weight="bold">极小</text>
    <text x="382" y="318" font-size="17" fill="#B45309">切线</text>
    <text x="64" y="88" font-size="19" fill="#0F766E" font-family="Cambria Math,serif">f′(x) = 0</text>
    <text x="302" y="468" font-size="18" fill="#3B5BDB" font-family="Cambria Math,serif">f′(x) &gt; 0 ⇒ f ↗</text>
    <text x="58" y="452" font-size="17" fill="#C8553D">x₁</text>
    <text x="486" y="440" font-size="17" fill="#C8553D">x₂</text>
  </svg>

  <div class="stats">
    <div class="card"><div class="num">{stats['n_papers']}</div><div class="lab">套全国卷</div><div class="desc">2022—2026 全部全国卷</div></div>
    <div class="card"><div class="num">{stats['n_occurrences']}</div><div class="lab">个卷面题次</div><div class="desc">含文理同题与同源变式</div></div>
    <div class="card"><div class="num">{stats['n_questions']}</div><div class="lab">道去重真题</div><div class="desc">按年份倒序，一题多卷合并</div></div>
    <div class="card"><div class="num">{stats['n_methods_blocks']}</div><div class="lab">条求解路径</div><div class="desc">通法保底 · 巧法提速</div></div>
    <div class="card"><div class="num">{stats['n_figures']}</div><div class="lab">幅精确图像</div><div class="desc">按解析式逐题精确绘制</div></div>
  </div>

  <div class="quote">
    <div class="q">“一题多解，不是把求导写几遍；<br>而是把同一个函数，翻译成不同的结构。”</div>
    <div class="s">先独立作答，再看精确图像与双栏解析；按年份刷题，按方法索引进阶。</div>
  </div>
  <div class="feature">
    <div>题目 + 作答留白</div><div>精确函数图</div><div>双栏带分隔线解析</div><div>题目索引</div><div>方法索引</div><div>方法补遗例题</div>
  </div>
  <div class="foot"><div>study-materials · 高考数学真题研究</div><div class="brand">FUNCTIONS &amp; DERIVATIVES · 2022—2026</div></div>
</div></body></html>"""
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": 1240, "height": 1754}, device_scale_factor=2)
        page.set_content(html, wait_until="load")
        page.screenshot(path=str(OUT), full_page=False)
        b.close()
    return OUT


if __name__ == "__main__":
    make_cover({"n_papers": 20, "n_occurrences": 52, "n_questions": 50, "n_methods_blocks": 0, "n_figures": 54})
