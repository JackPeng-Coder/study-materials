# -*- coding: utf-8 -*-
"""Generate the A4 cover PNG with Chromium (Playwright)."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "cover" / "cover.png"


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
.title{{position:absolute;left:58px;top:212px;font-size:148px;line-height:1.02;font-weight:900;letter-spacing:4px;color:#102A43}}
.title .accent{{color:#0F766E}}
.subtitle-big{{position:absolute;left:64px;top:398px;font-size:86px;line-height:1.1;font-weight:900;letter-spacing:10px;color:#B45309}}
.underline{{position:absolute;left:66px;top:510px;width:452px;height:9px;background:linear-gradient(90deg,#D97706 0%,#F2C66D 100%);border-radius:5px}}
.sub{{position:absolute;left:66px;top:604px;font-size:24px;letter-spacing:1.5px;color:#334E68;font-weight:500}}
.sub b{{color:#0F766E}}
.art{{position:absolute;right:24px;top:128px;width:470px;height:470px;opacity:.98}}
.chips{{position:absolute;left:64px;top:668px;display:flex;gap:14px}}
.chip{{padding:10px 18px;border:1.5px solid #BCCCDC;border-radius:999px;font-size:18px;color:#334E68;background:rgba(255,255,255,.55);letter-spacing:1px}}
.chip b{{color:#0F766E}}
.stats{{position:absolute;left:64px;top:900px;width:1112px;display:flex;gap:16px}}
.card{{flex:1;background:#FFFFFF;border-radius:18px;padding:22px 18px 18px;box-shadow:0 10px 28px rgba(16,42,67,.08);border-top:5px solid #0F766E}}
.card:nth-child(2){{border-top-color:#D97706}} .card:nth-child(3){{border-top-color:#3B5BDB}}
.card:nth-child(4){{border-top-color:#C8553D}} .card:nth-child(5){{border-top-color:#7C3AED}}
.num{{font-family:Georgia,"Times New Roman",serif;font-size:54px;font-weight:700;color:#102A43;line-height:1}}
.lab{{font-size:20px;font-weight:700;margin-top:10px;color:#102A43;letter-spacing:1px}}
.desc{{font-size:13px;color:#6B7280;margin-top:6px;line-height:1.45}}
.quote{{position:absolute;left:64px;top:1190px;width:1080px;border-left:6px solid #D97706;padding-left:26px}}
.quote .q{{font-size:31px;line-height:1.55;color:#102A43;font-weight:700;letter-spacing:1px}}
.quote .s{{font-size:19px;color:#52606D;margin-top:14px;letter-spacing:1px}}
.feature{{position:absolute;left:64px;top:1440px;width:1112px;display:flex;gap:12px;font-size:17px;color:#334E68}}
.feature div{{background:rgba(15,118,110,.08);padding:9px 16px;border-radius:10px}}
.foot{{position:absolute;left:0;bottom:0;width:100%;height:84px;background:#102A43;color:#D9E2EC;display:flex;align-items:center;justify-content:space-between;padding:0 64px;font-size:18px;letter-spacing:2px}}
.foot .brand{{font-family:Georgia,serif;color:#9FE3D8;letter-spacing:1.5px}}
.small-math{{font-family:"Cambria Math","Times New Roman",serif}}
</style></head><body><div class="page">
  <div class="topbar"><div>STUDY MATERIALS　/　高考数学真题研究</div><div class="right">2022 — 2026</div></div>
  <div class="rule"></div>
  <div class="kicker">近五年高考数学 · 全国卷 · 一题多解</div>
  <div class="title">圆锥<span class="accent">曲线</span></div>
  <div class="subtitle-big">多解精析</div>
  <div class="underline"></div>
  <div class="sub">20 套全国卷　·　逐题精确作图　·　双栏多解　·　题目与方法双索引</div>
  <div class="chips">
    <div class="chip"><b>椭圆</b> · 焦点三角形</div>
    <div class="chip"><b>双曲线</b> · 渐近线</div>
    <div class="chip"><b>抛物线</b> · 焦点弦</div>
    <div class="chip"><b>轨迹</b> · 定点定值</div>
  </div>

  <svg class="art" viewBox="0 0 560 560" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
        <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#CBD5E1" stroke-width="1" opacity=".55"/>
      </pattern>
      <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 0 L 10 5 L 0 10 z" fill="#52606D"/>
      </marker>
    </defs>
    <rect x="20" y="20" width="520" height="520" rx="26" fill="rgba(255,255,255,.62)" stroke="#D9E2EC"/>
    <rect x="20" y="20" width="520" height="520" rx="26" fill="url(#grid)"/>
    <!-- axes -->
    <line x1="55" y1="300" x2="525" y2="300" stroke="#52606D" stroke-width="2.2" marker-end="url(#arrow)"/>
    <line x1="270" y1="510" x2="270" y2="58" stroke="#52606D" stroke-width="2.2" marker-end="url(#arrow)"/>
    <text x="505" y="326" font-size="19" fill="#52606D" font-style="italic">x</text>
    <text x="286" y="72" font-size="19" fill="#52606D" font-style="italic">y</text>
    <text x="246" y="326" font-size="18" fill="#52606D" font-style="italic">O</text>
    <!-- ellipse -->
    <ellipse cx="270" cy="300" rx="206" ry="118" fill="none" stroke="#C8553D" stroke-width="5"/>
    <!-- hyperbola branches -->
    <path d="M 420 82 C 352 170, 338 236, 338 300 C 338 364, 352 430, 420 518" fill="none" stroke="#0F766E" stroke-width="5"/>
    <path d="M 120 82 C 188 170, 202 236, 202 300 C 202 364, 188 430, 120 518" fill="none" stroke="#0F766E" stroke-width="5"/>
    <!-- asymptotes -->
    <line x1="95" y1="100" x2="445" y2="500" stroke="#0F766E" stroke-width="2" stroke-dasharray="8 7" opacity=".55"/>
    <line x1="445" y1="100" x2="95" y2="500" stroke="#0F766E" stroke-width="2" stroke-dasharray="8 7" opacity=".55"/>
    <!-- parabola -->
    <path d="M 36 472 Q 236 472 302 56" fill="none" stroke="#3B5BDB" stroke-width="5"/>
    <!-- points and labels -->
    <circle cx="394" cy="300" r="8" fill="#D97706"/>
    <text x="398" y="284" font-size="19" fill="#B45309" font-style="italic">F₂</text>
    <circle cx="146" cy="300" r="8" fill="#D97706"/>
    <text x="116" y="284" font-size="19" fill="#B45309" font-style="italic">F₁</text>
    <circle cx="270" cy="182" r="7" fill="#C8553D"/>
    <text x="282" y="178" font-size="18" fill="#C8553D">A</text>
    <circle cx="438" cy="176" r="7" fill="#3B5BDB"/>
    <text x="448" y="170" font-size="18" fill="#3B5BDB">P</text>
    <line x1="394" y1="300" x2="438" y2="176" stroke="#D97706" stroke-width="2.2" stroke-dasharray="5 5"/>
    <text x="410" y="246" font-size="17" fill="#B45309">r = p/(1−e cos θ)</text>
    <text x="58" y="86" font-size="18" fill="#0F766E" font-family="Cambria Math,serif">x²/a² − y²/b² = 1</text>
    <text x="300" y="480" font-size="18" fill="#3B5BDB">y² = 2px</text>
    <text x="78" y="382" font-size="17" fill="#C8553D">x²/a² + y²/b² = 1</text>
  </svg>

  <div class="stats">
    <div class="card"><div class="num">{stats['n_papers']}</div><div class="lab">套全国卷</div><div class="desc">2022—2026 全部全国卷</div></div>
    <div class="card"><div class="num">{stats['n_occurrences']}</div><div class="lab">个卷面题次</div><div class="desc">含文理同题与跨卷重题</div></div>
    <div class="card"><div class="num">{stats['n_questions']}</div><div class="lab">道去重真题</div><div class="desc">按年份倒序，一题多卷合并</div></div>
    <div class="card"><div class="num">{stats['n_methods_blocks']}</div><div class="lab">条求解路径</div><div class="desc">通法保底 · 巧法提速</div></div>
    <div class="card"><div class="num">{stats['n_figures']}</div><div class="lab">幅精确图像</div><div class="desc">按方程逐题精确绘制</div></div>
  </div>

  <div class="quote">
    <div class="q">“一题多解，不是把答案写长；<br>而是把同一个条件，翻译成不同的数学语言。”</div>
    <div class="s">先独立作答，再看精确图像与双栏解析；按年份刷题，按方法索引进阶。</div>
  </div>
  <div class="feature">
    <div>题目 + 作答留白</div><div>精确坐标图</div><div>双栏带分隔线解析</div><div>题目索引</div><div>方法索引</div><div>方法补遗例题</div>
  </div>
  <div class="foot"><div>study-materials · 高考数学真题研究</div><div class="brand">CONIC SECTIONS · 2022—2026</div></div>
</div></body></html>"""
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": 1240, "height": 1754}, device_scale_factor=2)
        page.set_content(html, wait_until="load")
        page.screenshot(path=str(OUT), full_page=False)
        b.close()
    return OUT


if __name__ == "__main__":
    make_cover({"n_papers": 20, "n_occurrences": 56, "n_questions": 46, "n_methods_blocks": 0, "n_figures": 50})
