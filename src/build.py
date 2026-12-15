# -*- coding: utf-8 -*-
"""Build the complete DOCX. Usage: python src/build.py [--test-2026]"""
import sys, os, re, json, importlib
from pathlib import Path
from collections import OrderedDict, Counter
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL, WD_ROW_HEIGHT_RULE
from docx.enum.section import WD_SECTION, WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
sys.path.insert(0, str(SRC))
sys.path.insert(0, str(SRC / "figures"))
from content.model import METHODS, METHOD_NAMES, METHOD_DESC, METHOD_USE, Question, Method
from docx_helpers import *

ASSETS = ROOT / "assets"
FIG = ASSETS / "figures"
COVER = ASSETS / "cover"

NAVY = "102A43"
TEAL = "0F766E"
TEAL_D = "0B5F59"
AMBER = "B45309"
AMBER_B = "D97706"
TEXT = "1F2937"
MUTED = "6B7280"
LIGHT = "F8FAFC"
LIGHT_TEAL = "EAF6F4"
LIGHT_AMBER = "FFF8E7"
LIGHT_GRAY = "F3F4F6"
ROSE = "B42318"
BORDER = "D9E2EC"
def short_paper(paper):
    """Remove the parenthetical (文9/理8)-style suffix that repeats qno."""
    return re.sub(r"（[^）]*\d[^）]*）", "", paper).strip()


CN_BODY = "宋体"
CN_HEAD = "微软雅黑"
EN_BODY = "Times New Roman"
EN_HEAD = "Microsoft YaHei"


# ------------------------------------------------------------------ data
def load_questions():
    mods = []
    for name in ["content_2026", "content_2025", "content_2024", "content_2023", "content_2022"]:
        try:
            m = importlib.import_module("content." + name)
            mods.extend(m.QUESTIONS)
        except ModuleNotFoundError:
            continue
    # 整体先小题（单选、多选、填空），后大题（解答）；两类内部均按年份倒序。
    # 同一类别、同一年份内保持原稿的“按卷别、按题号”顺序（Python 的稳定排序）。
    def _small_first(q):
        small = 0 if q.qtype in ("单选", "多选", "填空") else 1
        return (small, -q.year)
    mods.sort(key=_small_first)
    # 重新连续编号，使正文、索引与书签中的 Qxx 与新顺序一致。
    for i, q in enumerate(mods, start=1):
        q.id = f"Q{i:02d}"
    return mods


def load_appendices():
    try:
        m = importlib.import_module("content.appendix")
        return m.EXAMPLES, m.FORMULA_SECTIONS
    except ModuleNotFoundError:
        return [], []


def collect_stats(questions, examples):
    years = Counter(q.year for q in questions)
    curves = Counter(q.curve for q in questions)
    methods_count = sum(len(q.methods) for q in questions) + sum(len(e.methods) for e in examples)
    method_usage = OrderedDict((c, []) for c, *_ in METHODS)
    for q in questions:
        for c in q.method_codes:
            method_usage[c].append(q.id)
    appendix_usage = OrderedDict((c, []) for c, *_ in METHODS)
    for e in examples:
        for c in e.method_codes:
            appendix_usage[c].append(e.id)
    return {
        "n_questions": len(questions),
        "n_papers": 20,
        "n_occurrences": 56,
        "n_years": len(years),
        "years": years,
        "curves": curves,
        "n_methods_blocks": methods_count,
        "method_usage": method_usage,
        "appendix_usage": appendix_usage,
        "n_figures": len(questions) + len(examples),
    }


# ------------------------------------------------------------------ styles
def setup_document():
    doc = Document()
    # base style
    st = doc.styles["Normal"]
    st.font.name = EN_BODY
    st.font.size = Pt(10.5)
    st.font.color.rgb = RGBColor.from_string(TEXT)
    rpr = st.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.insert(0, rf)
    rf.set(qn("w:ascii"), EN_BODY); rf.set(qn("w:hAnsi"), EN_BODY); rf.set(qn("w:eastAsia"), CN_BODY)
    pf = st.paragraph_format
    pf.space_before = Pt(0); pf.space_after = Pt(2); pf.line_spacing = 1.22
    # Heading 1
    h1 = doc.styles["Heading 1"]
    h1.font.name = EN_HEAD; h1.font.size = Pt(20); h1.font.bold = True
    h1.font.color.rgb = RGBColor.from_string(NAVY)
    rpr = h1.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.insert(0, rf)
    rf.set(qn("w:ascii"), EN_HEAD); rf.set(qn("w:hAnsi"), EN_HEAD); rf.set(qn("w:eastAsia"), CN_HEAD)
    # remove theme color override
    for el in rpr.findall(qn("w:color")):
        rpr.remove(el)
    col = OxmlElement("w:color"); col.set(qn("w:val"), NAVY); rpr.append(col)
    h1.paragraph_format.space_before = Pt(4); h1.paragraph_format.space_after = Pt(8)
    h1.paragraph_format.keep_with_next = True
    h1.paragraph_format.line_spacing = 1.05
    return doc


def style_heading1(p):
    """Apply extra visual formatting to a Heading 1 paragraph."""
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.left_indent = Cm(0.25)
    para_borders(p, left=(TEAL, 36), bottom=(TEAL, 10), space=6)
    return p


def add_front_heading(doc, title, subtitle=None, kicker=None):
    if kicker:
        p = doc.add_paragraph(); fmt_para(p, before=0, after=2, line=1.0)
        r = p.add_run(kicker); set_run_font(r, size=8.5, color=TEAL, bold=True, cn=CN_HEAD, en=EN_HEAD)
    p = doc.add_paragraph(); fmt_para(p, before=0, after=4, line=1.05, keep_next=True)
    r = p.add_run(title); set_run_font(r, size=22, color=NAVY, bold=True, cn=CN_HEAD, en=EN_HEAD)
    para_borders(p, bottom=(TEAL, 10), space=5)
    if subtitle:
        sp = doc.add_paragraph(); fmt_para(sp, before=4, after=10, line=1.2)
        add_inline(sp, subtitle, size=9.6, color=MUTED)
    return p


def page_break(doc):
    p = doc.add_paragraph(); fmt_para(p, before=0, after=0, line=1.0)
    p.add_run().add_break(WD_BREAK.PAGE)


# ------------------------------------------------------------------ headers
def apply_header_footer(section, width_cm=17.4, left_text="近五年高考数学全国卷 · 圆锥曲线多解精析", right_text="2022—2026"):
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False
    hp = section.header.paragraphs[0]
    for r in list(hp.runs):
        r._element.getparent().remove(r._element)
    hp.text = ""
    fmt_para(hp, before=0, after=0, line=1.0)
    hp.paragraph_format.tab_stops.add_tab_stop(Cm(8.25), WD_TAB_ALIGNMENT.CLEAR)
    hp.paragraph_format.tab_stops.add_tab_stop(Cm(16.5), WD_TAB_ALIGNMENT.CLEAR)
    hp.paragraph_format.tab_stops.add_tab_stop(Cm(width_cm), WD_TAB_ALIGNMENT.RIGHT)
    r = hp.add_run(left_text); set_run_font(r, size=8, color=MUTED, cn=CN_HEAD, en=EN_HEAD)
    r = hp.add_run("\t" + right_text); set_run_font(r, size=8, color=MUTED, cn=CN_HEAD, en=EN_HEAD)
    para_borders(hp, bottom=(BORDER, 4), space=2)
    fp = section.footer.paragraphs[0]
    for r in list(fp.runs):
        r._element.getparent().remove(r._element)
    fp.text = ""
    fmt_para(fp, before=0, after=0, line=1.0)
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_field(fp, " PAGE ", "1", size=8.5, color=MUTED)
    r = fp.add_run(" / "); set_run_font(r, size=8.5, color="9CA3AF")
    add_field(fp, " NUMPAGES ", "1", size=8.5, color=MUTED)
    para_borders(fp, top=(BORDER, 4), space=4)


# ------------------------------------------------------------------ cover & front
def add_cover(doc, stats):
    sec = doc.sections[0]
    set_page(sec, top=0, bottom=0, left=0, right=0, header=0, footer=0)
    p = doc.add_paragraph(); fmt_para(p, before=0, after=0, line=1.0)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cover = COVER / "cover.png"
    if cover.exists():
        p.add_run().add_picture(str(cover), width=Cm(21.0), height=Cm(29.7))
    else:
        r = p.add_run("【封面占位】")
        set_run_font(r, size=30, color=NAVY, bold=True, cn=CN_HEAD)
    # cover section has no header/footer
    for hf in [sec.header, sec.footer]:
        hf.is_linked_to_previous = False
        for pp in hf.paragraphs:
            pp.text = ""


def add_front_matter(doc, stats):
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    set_page(sec)
    apply_header_footer(sec, 17.4)
    # ---- 编写说明
    add_front_heading(doc, "编写说明", kicker="PREFACE · 写给正在备战高考的你",
                      subtitle="把近五年全国卷的圆锥曲线题，做成一本“可以自己先想、再对照多种思路”的案头书。")
    intro = [
        "圆锥曲线是高考数学解析几何的主阵地：它既考“定义与几何直观”，又考“方程与代数运算”，还常常承担压轴题的位置。复习时最怕两件事：一是题做得太散，不了解全国卷究竟反复考什么；二是题做对了，却只会一种设线联立的办法，换一个条件就无从下手。",
        "本书以 **2022—2026 年高考数学全国卷** 为范围，逐卷挑选全部圆锥曲线试题，按“先小题、后大题”分为两编；每一编内部均按年份倒序排列。小题包括单选、多选、填空，大题即解答题。同一道题在文科卷与理科卷（或不同卷别）中重复出现的，按“一题多卷”合并标注，既避免重复，也方便看出命题的继承关系。全书的每一道题都配有：**题目、作答留白、精确图像、答案速览、双栏多解解析、方法点评与易错提醒**。",
    ]
    for t in intro:
        p = doc.add_paragraph(); fmt_para(p, before=0, after=5, line=1.35, first=0.74)
        add_inline(p, t, size=10.4)
    # stats cards table
    cards = [
        (str(stats["n_papers"]), "套全国卷", "2022—2026 全部全国卷"),
        (str(stats["n_occurrences"]), "个卷面题次", "含文理同题与跨卷重题"),
        (str(stats["n_questions"]), "道去重真题", "一题多卷合并统计"),
        (str(stats["n_methods_blocks"]), "条求解路径", "每题至少 2—8 条思路"),
        (str(stats["n_figures"]), "幅精确图像", "逐题按方程精确绘制"),
    ]
    tbl = doc.add_table(rows=2, cols=len(cards)); tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_table_borders(tbl); set_table_width(tbl, 17.4, [17.4 / len(cards)] * len(cards))
    for i, (num, lab, sub) in enumerate(cards):
        c = tbl.cell(0, i); cell_shading(c, LIGHT_TEAL); cell_margins(c, 0.14, 0.04, 0.10, 0.10)
        p = c.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(p, before=2, after=0, line=1.0)
        r = p.add_run(num); set_run_font(r, size=20, color=TEAL, bold=True, cn=CN_HEAD, en=EN_HEAD)
        c2 = tbl.cell(1, i); cell_shading(c2, LIGHT_TEAL); cell_margins(c2, 0.02, 0.12, 0.08, 0.08)
        p = c2.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(p, before=0, after=1, line=1.0)
        r = p.add_run(lab); set_run_font(r, size=9, color=NAVY, bold=True, cn=CN_HEAD, en=EN_HEAD)
        p2 = c2.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(p2, before=0, after=2, line=1.0)
        r = p2.add_run(sub); set_run_font(r, size=7.2, color=MUTED)
    sp = doc.add_paragraph(); fmt_para(sp, before=0, after=2, line=1.0); r = sp.add_run(""); set_run_font(r, size=3)

    # 体例说明 two-column table of cards
    sections_text = [
        ("01  题目与留白", "题干完整保留，选择题选项齐全；题下留出 2.8—5.0 cm 的作答留白。建议先遮住后文，限时独立完成，再对照解析。"),
        ("02  精确图像", "每道题至少配一幅坐标图，均按题目方程、焦点、顶点、交点与角度精确绘制，并标注关键点；多情形题目配分区图。"),
        ("03  双栏多解", "解析区采用双栏排版并带分隔线。每道题给出 2—8 条求解路径，既保留“设线联立、韦达定理”的通用通法，也尽量呈现定义法、几何法、参数法、点差法、齐次化、坐标变换等更快或更本质的视角。"),
        ("04  索引与补遗", "卷首有题目索引与方法索引，均可按图索骥。正题未充分使用的常用方法（如光学性质、曲线系、极点极线），在附录 A 以补充例题呈现；附录 B 为公式与二级结论速查。"),
        ("05  多选与开放题", "多选题按选项逐项判断，并尽量用反例、特殊位置或二级结论提速；开放题与条件选择证明题给出完整方案，帮助形成“先选后证”的策略。"),
        ("06  严谨性说明", "所有答案均经独立验算，并与官方参考答案核对。2022 年全国乙卷理科第 11 题因题干缺少“两支/同支”限定，严格说有两个正确选项（A、C），本书保留并剖析两种构型；其余个别一题多卷的题号差异均在题头注明。"),
    ]
    tbl = doc.add_table(rows=3, cols=2); tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_table_borders(tbl); set_table_width(tbl, 17.4, [8.55, 8.55])
    for idx, (h, body) in enumerate(sections_text):
        rr, cc = divmod(idx, 2)
        c = tbl.cell(rr, cc); cell_shading(c, "F8FAFC"); cell_margins(c, 0.15, 0.15, 0.2, 0.2)
        p = c.paragraphs[0]; fmt_para(p, before=1, after=2, line=1.15, keep_next=True)
        r = p.add_run(h); set_run_font(r, size=9.4, color=TEAL_D, bold=True, cn=CN_HEAD, en=EN_HEAD)
        p2 = c.add_paragraph(); fmt_para(p2, before=0, after=2, line=1.28, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
        add_inline(p2, body, size=8.8)
    # usage advice
    p = doc.add_paragraph(); fmt_para(p, before=9, after=3, line=1.2, keep_next=True)
    r = p.add_run("使用建议"); set_run_font(r, size=11.5, color=NAVY, bold=True, cn=CN_HEAD, en=EN_HEAD)
    tips = [
        "**第一轮（按年份）**：每个年份先集中完成，检测自己在该年份全国卷中的真实水平；做完一题立即对照“答案速览”，错题再读解析。",
        "**第二轮（按方法）**：利用方法索引，把同一方法的题目串联起来，例如集中读“点差法与中点弦”“齐次化与斜率关系”“坐标变换与仿射”，形成方法模块。",
        "**第三轮（限时与表达）**：解答题只看题干与图，独立写出完整步骤后，再与本书的双栏解析对照，重点看“条件如何翻译”“运算如何简化”“等号如何取到”。",
    ]
    for t in tips:
        p = doc.add_paragraph(); fmt_para(p, before=0, after=2, line=1.28, left=0.42, hanging=0.36)
        r = p.add_run("▪ "); set_run_font(r, size=9, color=AMBER_B, bold=True)
        add_inline(p, t, size=9.6)
    p = doc.add_paragraph(); fmt_para(p, before=8, after=2, line=1.25)
    add_inline(p, "**编写说明**：本书中“解法条数”按相对独立的求解路径统计；同一路径的细小变形不重复计数。由于编者水平有限，书中若有不妥之处，欢迎读者指正。", size=8.8, color=MUTED)

    # ---- 考情总览 (new page)
    page_break(doc)
    add_front_heading(doc, "五年考情总览", kicker="OVERVIEW · 2022—2026",
                      subtitle="先看“考什么、怎么分布”，再进入逐题精练。以下统计以本书合并后的 46 道去重真题为口径。")
    stats_img = ASSETS / "stats_overview.png"
    if stats_img.exists():
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(p, before=2, after=2)
        add_picture_fit(p, stats_img, max_w=16.2, max_h=9.5)
        cap = doc.add_paragraph(); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(cap, before=0, after=8)
        r = cap.add_run("图 0-1　2022—2026 年全国卷圆锥曲线真题的年份、曲线类型与题型分布"); set_run_font(r, size=8.4, color=MUTED)
    # key insights in 2-col table
    insights = [
        ("命题主线", "椭圆、双曲线、抛物线三线并进。椭圆偏爱“焦点三角形、离心率、直线与椭圆的位置关系、面积与定点”；双曲线偏爱“离心率、渐近线、焦点三角形、定义与几何性质”；抛物线偏爱“定义与焦半径、焦点弦、准线与切线”。"),
        ("难度结构", "每年全国卷通常保持“2—3 道小题 + 1 道解答题”的配置。小题重定义、几何性质与快速运算；解答题重条件翻译、代数变形与最值/定点证明。2024 年新课标Ⅱ卷第 19 题把双曲线与数列、面积不变量结合，代表“解析几何 + 数列”的新综合方向。"),
        ("方法趋势", "“设线联立 + 韦达定理”仍是通法，但只靠它越来越不够：面积比、角度、定点、轨迹等问题，优先用几何转化、定义、点差法、齐次化、坐标变换或二级结论，往往能少算很多。2026 年两套卷的解答题分别考了“面积比 + 夹角最值”和“轨迹方程 + 二次曲线类型”，前者重几何转化，后者重参数与分类。"),
        ("复习建议", "① 先把定义、标准方程、焦点三角形、焦半径、焦点弦等基础打牢；② 再练“设线联立”的规范书写与整体代换；③ 最后按本书方法索引补上点差法、齐次化、参数法、坐标变换与极点极线等工具，做到“通法保底、巧法提速”。"),
    ]
    tbl = doc.add_table(rows=2, cols=2); tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_table_borders(tbl); set_table_width(tbl, 17.4, [8.7, 8.7])
    for i, (h, body) in enumerate(insights):
        r0, c0 = divmod(i, 2)
        c = tbl.cell(r0, c0); cell_shading(c, LIGHT if i % 2 == 0 else "FBFCFD"); cell_margins(c, 0.14, 0.14, 0.2, 0.2)
        p = c.paragraphs[0]; fmt_para(p, before=1, after=2, line=1.15, keep_next=True)
        r = p.add_run(h); set_run_font(r, size=9.8, color=TEAL_D, bold=True, cn=CN_HEAD, en=EN_HEAD)
        p2 = c.add_paragraph(); fmt_para(p2, before=0, after=2, line=1.3, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
        add_inline(p2, body, size=8.9)
    # statistics table of years
    p = doc.add_paragraph(); fmt_para(p, before=9, after=3, line=1.2, keep_next=True)
    r = p.add_run("表 0-1　分年份统计"); set_run_font(r, size=10.0, color=NAVY, bold=True, cn=CN_HEAD, en=EN_HEAD)
    year_rows = []
    for y in sorted(stats["years"].keys(), reverse=True):
        qs = [q for q in QUESTIONS if q.year == y]
        compact = {
            2026: "全国一卷、全国二卷", 2025: "全国一卷、全国二卷",
            2024: "新课标Ⅰ、Ⅱ卷；全国甲卷（文/理）",
            2023: "新课标Ⅰ、Ⅱ卷；全国甲、乙卷（文/理）",
            2022: "新高考Ⅰ、Ⅱ卷；全国甲、乙卷（文/理）",
        }.get(y, "")
        if not compact:
            papers_y = []
            for q in qs:
                if q.paper not in papers_y:
                    papers_y.append(q.paper)
            compact = "、".join(papers_y)
        curves = Counter(q.curve for q in qs)
        cstr = "、".join(f"{k}{v}" for k, v in curves.items())
        year_rows.append((str(y), str(len(qs)), compact, cstr))
    t = doc.add_table(rows=1 + len(year_rows), cols=4); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_table_borders(t); set_table_width(t, 17.4, [2.2, 2.4, 6.4, 6.4])
    for j, h in enumerate(["年份", "去重题数", "涉及全国卷", "曲线类型分布"]):
        c = t.cell(0, j); cell_shading(c, NAVY); cell_margins(c, 0.08, 0.08, 0.12, 0.12)
        pp = c.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(pp, before=0, after=0, line=1.0)
        rr = pp.add_run(h); set_run_font(rr, size=8.6, color="FFFFFF", bold=True, cn=CN_HEAD, en=EN_HEAD)
    for i, row in enumerate(year_rows, start=1):
        for j, val in enumerate(row):
            c = t.cell(i, j); cell_shading(c, LIGHT if i % 2 else "FFFFFF"); cell_margins(c, 0.06, 0.06, 0.12, 0.12)
            pp = c.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER if j < 2 else WD_ALIGN_PARAGRAPH.LEFT
            fmt_para(pp, before=0, after=0, line=1.05)
            rr = pp.add_run(val); set_run_font(rr, size=8.5, color=TEXT)

    # ---- 目录 (new page)
    page_break(doc)
    add_front_heading(doc, "目录", kicker="CONTENTS", subtitle="目录仅列年份章节与附录；逐题页码见随后的“题目索引”。")
    p = doc.add_paragraph(); fmt_para(p, before=4, after=2)
    add_toc_field(p)


# ------------------------------------------------------------------ landscape indexes
def add_indexes(doc, stats, examples):
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    set_page(sec, landscape=True, top=1.4, bottom=1.3, left=1.5, right=1.5, header=0.7, footer=0.7)
    apply_header_footer(sec, 26.7)
    add_front_heading(doc, "题目索引", kicker="QUESTION INDEX · 46 道真题 · 整体先小题后大题",
                      subtitle="整体先小题（单选、多选、填空）、后大题（解答）；两类内部均按年份倒序。“方法标签”对应方法索引编码，“页码”为正文起始页。")
    cols = [1.15, 1.05, 2.65, 1.65, 1.75, 1.25, 7.3, 4.4, 4.3, 1.2]
    headers = ["编号", "年份", "卷别", "原题号", "题型/分值", "曲线", "核心考点", "方法标签", "答案", "页码"]
    t = doc.add_table(rows=1, cols=len(headers)); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_table_borders(t); set_table_width(t, sum(cols), cols)
    for j, h in enumerate(headers):
        c = t.cell(0, j); cell_shading(c, NAVY); cell_margins(c, 0.06, 0.06, 0.07, 0.07)
        pp = c.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(pp, before=0, after=0, line=1.0)
        rr = pp.add_run(h); set_run_font(rr, size=8.2, color="FFFFFF", bold=True, cn=CN_HEAD, en=EN_HEAD)
    set_repeat_header(t.rows[0])
    for i, q in enumerate(QUESTIONS, start=1):
        row = t.add_row()
        vals = [q.id, str(q.year), short_paper(q.paper), q.qno, f"{q.qtype}/{q.score}", q.curve, q.topics,
                " ".join(q.method_codes), q.short_answer or q.answer]
        for j, val in enumerate(vals):
            c = row.cells[j]; cell_shading(c, "F8FAFC" if i % 2 else "FFFFFF"); cell_margins(c, 0.05, 0.05, 0.07, 0.07)
            pp = c.paragraphs[0]; fmt_para(pp, before=0, after=0, line=1.03)
            pp.alignment = WD_ALIGN_PARAGRAPH.CENTER if j in (0, 1, 2, 3, 4, 5) else WD_ALIGN_PARAGRAPH.LEFT
            if j == 0:
                add_inline(pp, val, size=8.0, color=TEAL_D, bold=True, cn=CN_HEAD, en=EN_HEAD)
            elif j in (7,):
                add_inline(pp, val, size=7.4, color=TEAL_D, cn=CN_HEAD, en=EN_HEAD)
            elif j == 5:
                add_inline(pp, val, size=8.0, color=TEAL_D, bold=True, cn=CN_HEAD, en=EN_HEAD)
            elif j == 8:
                add_inline(pp, val, size=7.5)
            else:
                add_inline(pp, val, size=7.9)
        c = row.cells[9]; cell_shading(c, "F8FAFC" if i % 2 else "FFFFFF"); cell_margins(c, 0.05, 0.05, 0.07, 0.07)
        pp = c.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(pp, before=0, after=0, line=1.0)
        add_pageref(pp, f"q_{q.id}", "00", size=8.0, color=TEXT, bold=True)
    # footnote style
    p = doc.add_paragraph(); fmt_para(p, before=4, after=0, line=1.1)
    add_inline(p, "注：①“卷别”中“全国甲（文/理）”等表示文理同题合并；② 2022 年全国乙卷理科第 11 题官方答案为 C，严格说 A、C 均可，详见 Q31 题解析；③“方法标签”编号说明见下一页。", size=7.8, color=MUTED)

    # 方法索引 new page (landscape)
    page_break(doc)
    add_front_heading(doc, "方法索引", kicker="METHOD INDEX · 26 种方法 · 按“定义—代数—变换—最值—策略”排列",
                      subtitle="编码用于题目索引与解析标题；同一道题可对应多个方法。附录 A 的补充例题用 A1—A4 标注。")
    mcols = [1.15, 3.0, 7.3, 5.45, 7.2, 2.6]
    mheaders = ["编码", "方法名称", "核心思想", "适用信号", "对应题目（含补充例题）", "使用频次"]
    mt = doc.add_table(rows=1, cols=len(mheaders)); mt.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_table_borders(mt); set_table_width(mt, sum(mcols), mcols)
    for j, h in enumerate(mheaders):
        c = mt.cell(0, j); cell_shading(c, NAVY); cell_margins(c, 0.05, 0.05, 0.07, 0.07)
        pp = c.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(pp, before=0, after=0, line=1.0)
        rr = pp.add_run(h); set_run_font(rr, size=8.0, color="FFFFFF", bold=True, cn=CN_HEAD, en=EN_HEAD)
    set_repeat_header(mt.rows[0])
    for i, (code, name, desc, use) in enumerate(METHODS, start=1):
        row = mt.add_row()
        qids = stats["method_usage"].get(code, [])
        aids = stats["appendix_usage"].get(code, [])
        ids = "、".join(qids + aids) if (qids or aids) else "—"
        freq = f"{len(qids)} 题" + (f" + 补 {len(aids)}" if aids else "")
        vals = [code, name, desc, use, ids, freq]
        for j, val in enumerate(vals):
            c = row.cells[j]; cell_shading(c, "F8FAFC" if i % 2 else "FFFFFF"); cell_margins(c, 0.04, 0.04, 0.07, 0.07)
            pp = c.paragraphs[0]; fmt_para(pp, before=0, after=0, line=1.03)
            pp.alignment = WD_ALIGN_PARAGRAPH.CENTER if j in (0, 5) else WD_ALIGN_PARAGRAPH.LEFT
            if j == 0:
                add_inline(pp, val, size=8.0, color=TEAL_D, bold=True, cn=CN_HEAD, en=EN_HEAD)
            elif j == 1:
                add_inline(pp, val, size=8.0, color=NAVY, bold=True, cn=CN_HEAD, en=EN_HEAD)
            elif j == 4:
                add_inline(pp, val, size=7.5, color=TEAL_D)
            else:
                add_inline(pp, val, size=7.6)
    p = doc.add_paragraph(); fmt_para(p, before=4, after=0, line=1.1)
    add_inline(p, "读法示例：Q45 使用 M08、M18、M17 等方法，表示该题解析包含“抛物线参数方程”“函数与导数法”“基本不等式与柯西”；M25 仅在附录 A 的补充例题中出现（0 题 + 补 3），属于“正题未使用、以例题补足”的方法。", size=7.8, color=MUTED)



# ------------------------------------------------------------------ part dividers
def _part_kicker(doc, text):
    p = doc.add_paragraph(); fmt_para(p, before=0, after=4, line=1.0)
    r = p.add_run(text); set_run_font(r, size=9.0, color=TEAL, bold=True, cn=CN_HEAD, en=EN_HEAD)


def _part_title(doc, title, bookmark, subtitle, intro):
    p = doc.add_paragraph(style="Heading 1")
    r = p.add_run(title); set_run_font(r, size=28, color=NAVY, bold=True, cn=CN_HEAD, en=EN_HEAD)
    style_heading1(p)
    add_bookmark(p, bookmark, 8501 if bookmark == "part_I" else 8502)
    sp = doc.add_paragraph(); fmt_para(sp, before=2, after=4, line=1.2)
    add_inline(sp, subtitle, size=13.0, color=AMBER, bold=True, cn=CN_HEAD, en=EN_HEAD)
    ip = doc.add_paragraph(); fmt_para(ip, before=0, after=7, line=1.32, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    add_inline(ip, intro, size=9.8)


def _part_cards(doc, cards):
    tbl = doc.add_table(rows=2, cols=len(cards)); tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_table_borders(tbl); set_table_width(tbl, 17.4, [17.4 / len(cards)] * len(cards))
    for i, (num, lab, sub) in enumerate(cards):
        c = tbl.cell(0, i); cell_shading(c, LIGHT_TEAL); cell_margins(c, 0.12, 0.03, 0.08, 0.08)
        p = c.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(p, before=1, after=0, line=1.0)
        r = p.add_run(num); set_run_font(r, size=22, color=TEAL, bold=True, cn=CN_HEAD, en=EN_HEAD)
        c2 = tbl.cell(1, i); cell_shading(c2, LIGHT_TEAL); cell_margins(c2, 0.02, 0.10, 0.06, 0.06)
        p = c2.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(p, before=0, after=0, line=1.0)
        r = p.add_run(lab); set_run_font(r, size=8.8, color=NAVY, bold=True, cn=CN_HEAD, en=EN_HEAD)
        p2 = c2.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(p2, before=0, after=1, line=1.0)
        r = p2.add_run(sub); set_run_font(r, size=7.2, color=MUTED)


def add_part_divider_one(doc):
    small = [q for q in QUESTIONS if q.qtype != "解答"]
    years = sorted({q.year for q in small}, reverse=True)
    small_paths = sum(len(q.methods) for q in small)
    cnt = Counter(q.qtype for q in small)
    sec = doc.add_section(WD_SECTION.NEW_PAGE); set_page(sec); apply_header_footer(sec, 17.4); set_cols(sec, 1, False)
    _part_kicker(doc, "PART I · SMALL QUESTIONS · 选填先行")
    _part_title(doc, "第一编　小题篇", "part_I", "先把定义、性质与快速运算做熟，再进入综合大题",
                "本编收录 2022—2026 年全国卷圆锥曲线全部**小题**（单选、多选、填空），共 31 道。整体按年份倒序排列，每年只呈现该年的小题；该年的解答题统一放入第二编。小题重定义、几何性质与算理，建议限时 3—8 分钟完成，再对照解析。")
    _part_cards(doc, [
        (str(len(small)), "道小题", "单选 + 多选 + 填空"),
        (str(len(years)), "个年份", "2026 → 2022"),
        (f"{cnt.get('单选',0)} / {cnt.get('多选',0)} / {cnt.get('填空',0)}", "单选 / 多选 / 填空", "按题型分布"),
        (str(small_paths), "条求解路径", "每题 2—3 条为主"),
    ])
    hp = doc.add_paragraph(); fmt_para(hp, before=12, after=3, line=1.12, keep_next=True)
    shade_paragraph(hp, LIGHT_TEAL); para_borders(hp, left=(TEAL, 18), space=4)
    hp.paragraph_format.left_indent = Cm(0.1)
    r = hp.add_run("本编导航"); set_run_font(r, size=10.0, color=TEAL_D, bold=True, cn=CN_HEAD, en=EN_HEAD)
    r = hp.add_run("　按年份倒序 · 页码可点击跳转"); set_run_font(r, size=8.0, color=MUTED, cn=CN_HEAD, en=EN_HEAD)
    cols = [1.4, 1.6, 9.8, 2.8, 1.8]
    t = doc.add_table(rows=1, cols=5); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_table_borders(t); set_table_width(t, 17.4, cols)
    for j, h in enumerate(["年份", "小题数", "涉及全国卷", "首题", "起始页"]):
        c = t.cell(0, j); cell_shading(c, NAVY); cell_margins(c, 0.06, 0.06, 0.10, 0.10)
        pp = c.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(pp, before=0, after=0, line=1.0)
        rr = pp.add_run(h); set_run_font(rr, size=8.4, color="FFFFFF", bold=True, cn=CN_HEAD, en=EN_HEAD)
    for i, y in enumerate(years, start=1):
        qs = [q for q in small if q.year == y]
        first = qs[0]
        row = t.add_row()
        vals = [str(y), str(len(qs)), "、".join(dict.fromkeys(short_paper(q.paper) for q in qs)), first.id]
        for j, val in enumerate(vals):
            c = row.cells[j]; cell_shading(c, "F8FAFC" if i % 2 else "FFFFFF"); cell_margins(c, 0.05, 0.05, 0.08, 0.08)
            pp = c.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER if j != 2 else WD_ALIGN_PARAGRAPH.LEFT
            fmt_para(pp, before=0, after=0, line=1.05)
            add_inline(pp, val, size=8.3, color=TEXT)
        c = row.cells[4]; cell_shading(c, "F8FAFC" if i % 2 else "FFFFFF"); cell_margins(c, 0.05, 0.05, 0.08, 0.08)
        pp = c.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(pp, before=0, after=0, line=1.0)
        add_pageref(pp, f"q_{first.id}", "00", size=8.3, color=TEXT, bold=True)
    p = doc.add_paragraph(); fmt_para(p, before=8, after=0, line=1.25)
    add_inline(p, "**建议**：先用 3—8 分钟独立完成，再读“答案速览”和双栏解析；若一道小题用了超过 8 分钟，说明入口选错，优先回看“方法标签”中更轻的定义法、几何法或特殊值法。", size=8.8, color=MUTED)


def add_part_divider_two(doc):
    big = [q for q in QUESTIONS if q.qtype == "解答"]
    years = sorted({q.year for q in big}, reverse=True)
    big_paths = sum(len(q.methods) for q in big)
    sec = doc.add_section(WD_SECTION.NEW_PAGE); set_page(sec); apply_header_footer(sec, 17.4); set_cols(sec, 1, False)
    _part_kicker(doc, "PART II · FREE RESPONSE · 综合表达")
    _part_title(doc, "第二编　大题篇", "part_II", "从“会算”到“会写”：条件翻译、代数变形、最值与证明",
                "本编收录 2022—2026 年全国卷圆锥曲线全部**解答题**，共 15 道。整体仍按年份倒序；每题独立成页，保留完整的设问、作答留白、精确图像与双栏多解。大题的关键不是“算完”，而是把面积、斜率、角度、向量、轨迹等条件翻译成最合适的代数结构，并把等号、范围与分类讨论写清楚。")
    _part_cards(doc, [
        (str(len(big)), "道解答题", "五年全国卷全部大题"),
        (str(len(years)), "个年份", "2026 → 2022"),
        ("1", "道 / 套", "每套全国卷的圆锥曲线大题"),
        (str(big_paths), "条求解路径", "每题 3—8 条为主"),
    ])
    hp = doc.add_paragraph(); fmt_para(hp, before=12, after=3, line=1.12, keep_next=True)
    shade_paragraph(hp, LIGHT_TEAL); para_borders(hp, left=(TEAL, 18), space=4)
    hp.paragraph_format.left_indent = Cm(0.1)
    r = hp.add_run("本编题目总览"); set_run_font(r, size=10.0, color=TEAL_D, bold=True, cn=CN_HEAD, en=EN_HEAD)
    r = hp.add_run("　按年份倒序 · 页码可点击跳转"); set_run_font(r, size=8.0, color=MUTED, cn=CN_HEAD, en=EN_HEAD)
    cols = [1.0, 0.8, 3.2, 1.6, 1.0, 5.6, 3.2, 1.0]
    t = doc.add_table(rows=1, cols=8); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_table_borders(t); set_table_width(t, 17.4, cols)
    for j, h in enumerate(["编号", "年份", "卷别", "原题号", "曲线", "核心考点", "方法标签", "页"]):
        c = t.cell(0, j); cell_shading(c, NAVY); cell_margins(c, 0.025, 0.025, 0.05, 0.05)
        pp = c.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(pp, before=0, after=0, line=1.0)
        rr = pp.add_run(h); set_run_font(rr, size=7.5, color="FFFFFF", bold=True, cn=CN_HEAD, en=EN_HEAD)
    for i, q in enumerate(big, start=1):
        row = t.add_row()
        topic_short = "；".join([x for x in q.topics.split("；") if x][:2])
        codes = q.method_codes[:4]
        method_short = " ".join(codes) + ("…" if len(q.method_codes) > 4 else "")
        vals = [q.id, str(q.year), short_paper(q.paper), q.qno, q.curve, topic_short, method_short]
        for j, val in enumerate(vals):
            c = row.cells[j]; cell_shading(c, "F8FAFC" if i % 2 else "FFFFFF"); cell_margins(c, 0.025, 0.025, 0.05, 0.05)
            pp = c.paragraphs[0]; fmt_para(pp, before=0, after=0, line=0.99)
            pp.alignment = WD_ALIGN_PARAGRAPH.CENTER if j in (0, 1, 3, 4) else WD_ALIGN_PARAGRAPH.LEFT
            if j == 0:
                add_inline(pp, val, size=7.4, color=TEAL_D, bold=True, cn=CN_HEAD, en=EN_HEAD)
            elif j == 4:
                add_inline(pp, val, size=7.4, color=TEAL_D, bold=True, cn=CN_HEAD, en=EN_HEAD)
            elif j == 6:
                add_inline(pp, val, size=7.1, color=TEAL_D, cn=CN_HEAD, en=EN_HEAD)
            else:
                add_inline(pp, val, size=7.4)
        c = row.cells[7]; cell_shading(c, "F8FAFC" if i % 2 else "FFFFFF"); cell_margins(c, 0.025, 0.025, 0.05, 0.05)
        pp = c.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(pp, before=0, after=0, line=1.0)
        add_pageref(pp, f"q_{q.id}", "00", size=7.5, color=TEXT, bold=True)
    p = doc.add_paragraph(); fmt_para(p, before=5, after=0, line=1.2)
    add_inline(p, "**建议**：先按年份成套完成，再回到第一编补小题；二轮复习时按方法索引横向串联，把“面积比”“定点定值”“轨迹与分类”“角度与最值”分别做成专题。", size=8.3, color=MUTED)


# ------------------------------------------------------------------ question rendering
def add_year_header(doc, year, stats, qs=None):
    from content.year_intros import YEAR_INTROS
    intro = YEAR_INTROS.get(year, {})
    if qs is None:
        qs = [x for x in QUESTIONS if x.year == year and x.qtype != "解答"]
    title = f"{year} 年 · {intro.get('papers', '全国卷')} · 小题"
    p = doc.add_paragraph(style="Heading 1")
    r = p.add_run(title)
    set_run_font(r, size=17.5 if len(title) > 22 else 20, color=NAVY, bold=True, cn=CN_HEAD, en=EN_HEAD)
    style_heading1(p)
    add_bookmark(p, f"year_{year}", 9000 + (2100 - year) % 100)
    # subtitle and small stats line
    if intro.get("tagline"):
        sp = doc.add_paragraph(); fmt_para(sp, before=1, after=2, line=1.18)
        add_inline(sp, intro["tagline"], size=9.4, color=TEAL_D, bold=False)
    if intro.get("overview"):
        p2 = doc.add_paragraph(); fmt_para(p2, before=0, after=3, line=1.24, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
        add_inline(p2, intro["overview"], size=9.0, color=TEXT)
    if intro.get("bullets"):
        for b in intro["bullets"]:
            bp = doc.add_paragraph(); fmt_para(bp, before=0, after=0.8, line=1.17, left=0.34, hanging=0.28)
            r = bp.add_run("▸ "); set_run_font(r, size=8.2, color=AMBER_B, bold=True)
            add_inline(bp, b, size=8.5, color=TEXT)
    # 本年小题速览（本编只排小题；解答题见第二编）
    hp = doc.add_paragraph(); fmt_para(hp, before=9, after=3, line=1.12, keep_next=True)
    shade_paragraph(hp, LIGHT_TEAL); para_borders(hp, left=(TEAL, 18), space=4)
    hp.paragraph_format.left_indent = Cm(0.1)
    r = hp.add_run("本年小题速览"); set_run_font(r, size=10.0, color=TEAL_D, bold=True, cn=CN_HEAD, en=EN_HEAD)
    r = hp.add_run(f"　共 {len(qs)} 道　·　本年解答题见第二编　·　页码可点击跳转"); set_run_font(r, size=7.8, color=MUTED, cn=CN_HEAD, en=EN_HEAD)
    cols = [1.3, 3.7, 1.5, 1.2, 6.6, 2.2, 0.9]
    t = doc.add_table(rows=1, cols=7); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_table_borders(t); set_table_width(t, 17.4, cols)
    for j, h in enumerate(["编号", "卷别·题号", "题型", "曲线", "核心考点", "方法标签", "页"]):
        c = t.cell(0, j); cell_shading(c, NAVY); cell_margins(c, 0.06, 0.06, 0.08, 0.08)
        pp = c.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(pp, before=0, after=0, line=1.0)
        rr = pp.add_run(h); set_run_font(rr, size=8.2, color="FFFFFF", bold=True, cn=CN_HEAD, en=EN_HEAD)
    for i, x in enumerate(qs, start=1):
        row = t.add_row()
        vals = [x.id, f"{short_paper(x.paper)}·{x.qno}", x.qtype, x.curve, x.topics, " ".join(x.method_codes)]
        for j, val in enumerate(vals):
            c = row.cells[j]; cell_shading(c, "F8FAFC" if i % 2 else "FFFFFF"); cell_margins(c, 0.03, 0.03, 0.07, 0.07)
            pp = c.paragraphs[0]; fmt_para(pp, before=0, after=0, line=1.02)
            pp.alignment = WD_ALIGN_PARAGRAPH.CENTER if j in (0, 1, 2, 3) else WD_ALIGN_PARAGRAPH.LEFT
            if j == 0:
                add_inline(pp, val, size=7.9, color=TEAL_D, bold=True, cn=CN_HEAD, en=EN_HEAD)
            elif j == 5:
                add_inline(pp, val, size=7.2, color=TEAL_D, cn=CN_HEAD, en=EN_HEAD)
            elif j == 3:
                add_inline(pp, val, size=7.9, color=TEAL_D, bold=True, cn=CN_HEAD, en=EN_HEAD)
            else:
                add_inline(pp, val, size=7.7)
        c = row.cells[6]; cell_shading(c, "F8FAFC" if i % 2 else "FFFFFF"); cell_margins(c, 0.05, 0.05, 0.08, 0.08)
        pp = c.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(pp, before=0, after=0, line=1.0)
        add_pageref(pp, f"q_{x.id}", "00", size=8.1, color=TEXT, bold=True)
    tip = doc.add_paragraph(); fmt_para(tip, before=4, after=0, line=1.2)
    add_inline(tip, "本编先列本年全部小题；本年解答题统一收录在第二编“大题篇”。", size=7.8, color=MUTED)


def add_question_header(doc, q, idx, total=None):
    p = doc.add_paragraph(); fmt_para(p, before=0, after=3, line=1.0)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(17.4), WD_TAB_ALIGNMENT.RIGHT)
    # badge
    r = p.add_run(f"  {q.id}  ")
    set_run_font(r, size=10.5, color="FFFFFF", bold=True, cn=CN_HEAD, en=EN_HEAD)
    r._element.get_or_add_rPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), NAVY)
    r._element.get_or_add_rPr().append(shd)
    r = p.add_run("   ")
    set_run_font(r, size=10.5)
    yr = q.display_year or str(q.year)
    sp = short_paper(q.paper)
    if q.display_year:
        head_txt = f"{yr} · {sp} · {q.qno}"
    elif re.fullmatch(r"\d+", q.qno):
        head_txt = f"{yr} · {sp} · 第{q.qno}题"
    else:
        head_txt = f"{yr} · {sp} · {q.qno}"
    r = p.add_run(head_txt)
    set_run_font(r, size=15.5, color=NAVY, bold=True, cn=CN_HEAD, en=EN_HEAD)
    right_txt = f"{q.qtype}" if q.display_year else f"{q.qtype}题 · {q.score} 分"
    r = p.add_run("\t" + right_txt)
    set_run_font(r, size=9.2, color=MUTED, cn=CN_HEAD, en=EN_HEAD)
    para_borders(p, bottom=(TEAL, 12), space=4)
    add_bookmark(p, f"q_{q.id}", 1000 + idx)
    # meta line
    mp = doc.add_paragraph(); fmt_para(mp, before=1, after=5, line=1.12, keep_next=True)
    tags = " · ".join(f"{c} {METHOD_NAMES.get(c, c)}" for c in q.method_codes[:5])
    if len(q.method_codes) > 5:
        tags += f" 等 {len(q.method_codes)} 类"
    meta = f"曲线：**{q.curve}**　｜　难度：**{q.difficulty}**　｜　核心方法：{tags}"
    add_inline(mp, meta, size=8.3, color=MUTED, cn=CN_HEAD, en=EN_HEAD)


def add_question_box(doc, q):
    tbl = doc.add_table(rows=1, cols=1); tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_width(tbl, 17.4, [17.4]); no_table_borders(tbl)
    cell = tbl.cell(0, 0)
    cell_shading(cell, "F8FAFC")
    cell_borders(cell, left=(TEAL, 24, "single"), top=(BORDER, 4, "single"), bottom=(BORDER, 4, "single"), right=(BORDER, 4, "single"))
    cell_margins(cell, top=0.18, bottom=0.20, left=0.30, right=0.28)
    p0 = cell.paragraphs[0]; fmt_para(p0, before=0, after=3, line=1.0)
    r = p0.add_run("题 目"); set_run_font(r, size=8.2, color=TEAL, bold=True, cn=CN_HEAD, en=EN_HEAD)
    r = p0.add_run("　PROBLEM"); set_run_font(r, size=7.0, color="9CA3AF", bold=True, cn=CN_HEAD, en=EN_HEAD)
    for blk in q.stem:
        if isinstance(blk, str):
            p = cell.add_paragraph(); fmt_para(p, before=0, after=2.5, line=1.34, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
            add_inline(p, blk, size=10.5)
        elif isinstance(blk, tuple) and blk[0] == "eq":
            p = cell.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(p, before=1, after=3, line=1.15)
            add_omml(p, blk[1], half_points=21)
        elif isinstance(blk, tuple) and blk[0] == "sub":
            p = cell.add_paragraph(); fmt_para(p, before=2, after=1.5, line=1.25)
            add_inline(p, blk[1], size=10.3)
    if q.options:
        long_opts = max(len(t) for _, t in q.options) > 26
        two = (q.options_twocol is True) or (q.options_twocol is None and not long_opts and len(q.options) == 4)
        if two:
            nrows = 2; ncols = 2
            nt = cell.add_table(rows=nrows, cols=ncols); no_table_borders(nt)
            set_table_width(nt, 16.2, [8.1, 8.1])
            for k, (lab, txt) in enumerate(q.options):
                rr, cc = divmod(k, 2)
                nc = nt.cell(rr, cc); cell_margins(nc, 0.02, 0.02, 0.06, 0.06)
                pp = nc.paragraphs[0]; fmt_para(pp, before=0, after=0, line=1.25)
                add_inline(pp, f"({lab})　{txt}", size=10.2)
            tail = cell.add_paragraph(); fmt_para(tail, before=0, after=0, line=1.0)
            r = tail.add_run(""); set_run_font(r, size=1)
        else:
            for lab, txt in q.options:
                pp = cell.add_paragraph(); fmt_para(pp, before=0, after=1.5, line=1.26, left=0.55, hanging=0.55)
                add_inline(pp, f"({lab})　{txt}", size=10.2)


def add_blank_space(doc, q):
    tbl = doc.add_table(rows=1, cols=1); tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_width(tbl, 17.4, [17.4]); no_table_borders(tbl)
    row = tbl.rows[0]; row_height(row, q.blank_cm, "exact"); prevent_row_split(row)
    cell = tbl.cell(0, 0); cell_shading(cell, "FCFCFD")
    cell_borders(cell, top=("E5E7EB", 4, "dashed"), bottom=("E5E7EB", 4, "dashed"), left=("E5E7EB", 4, "dashed"), right=("E5E7EB", 4, "dashed"))
    cell_margins(cell, top=0.10, bottom=0.08, left=0.28, right=0.28)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
    p0 = cell.paragraphs[0]; fmt_para(p0, before=0, after=1, line=1.0)
    p0.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p0.add_run("作答留白 · 请先独立完成，再看解析"); set_run_font(r, size=7.2, color="9CA3AF", cn=CN_HEAD, en=EN_HEAD)
    nlines = 2 if q.blank_cm <= 3.1 else (3 if q.blank_cm <= 3.8 else (4 if q.blank_cm <= 5.0 else 5))
    for i in range(nlines):
        pp = cell.add_paragraph(); fmt_para(pp, before=0, after=0, line=Pt(17.5))
        pp.paragraph_format.line_spacing = Pt(17.5)
        pp.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        r = pp.add_run(" "); set_run_font(r, size=5)
        para_borders(pp, bottom=("D1D5DB", 4), space=0)
        # only dotted visual
        pPr = pp._p.get_or_add_pPr()
        pBdr = pPr.find(qn("w:pBdr"))
        if pBdr is not None:
            for b in pBdr:
                b.set(qn("w:val"), "dotted")


def add_figure(doc, q):
    path = FIG / q.fig
    if not path.exists():
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(f"[缺少图 {q.fig}]"); set_run_font(r, size=9, color=ROSE)
        return
    w, h = Image.open(path).size
    aspect = w / h
    max_w = 15.2
    max_h = 9.6 if aspect > 1.25 else 10.4
    if q.display_year:
        max_w, max_h = 14.4, 7.1
    elif q.id == "Q33":
        max_w, max_h = 13.2, 7.7
    width_cm = min(max_w, max_h * aspect)
    height_cm = width_cm / aspect
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(p, before=3, after=1.5, line=1.0, keep_next=True)
    run = p.add_run(); run.add_picture(str(path), width=Cm(width_cm), height=Cm(height_cm))
    cap = doc.add_paragraph(); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER; fmt_para(cap, before=0, after=4, line=1.15)
    add_inline(cap, f"图 {q.id}　{q.fig_caption}", size=8.1, color=MUTED)


def add_answer_strip(doc, q):
    tbl = doc.add_table(rows=1, cols=1); tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_width(tbl, 17.4, [17.4]); no_table_borders(tbl)
    cell = tbl.cell(0, 0); cell_shading(cell, LIGHT_AMBER)
    cell_borders(cell, left=(AMBER_B, 24, "single"), top=("FDE68A", 4, "single"), bottom=("FDE68A", 4, "single"), right=("FDE68A", 4, "single"))
    cell_margins(cell, top=0.12, bottom=0.12, left=0.28, right=0.26)
    p = cell.paragraphs[0]; fmt_para(p, before=0, after=0, line=1.25)
    r = p.add_run("答案速览　"); set_run_font(r, size=9.0, color=AMBER, bold=True, cn=CN_HEAD, en=EN_HEAD)
    add_inline(p, q.answer, size=9.5, color=TEXT)
    if q.source_note:
        p2 = cell.add_paragraph(); fmt_para(p2, before=2, after=0, line=1.22)
        add_inline(p2, "特别说明：" + q.source_note, size=8.7, color=ROSE, bold=True)


def _est_block_height(m):
    import math
    h = 1.4
    for blk in m.body:
        if isinstance(blk, str):
            txt = re.sub(r"\$[^$]+\$", "xxxxxx", blk)
            h += max(1, math.ceil(len(txt) / 34)) * 0.47 + 0.08
        elif isinstance(blk, tuple) and blk[0] == "eq":
            h += 0.95
        elif isinstance(blk, tuple) and blk[0] in ("bullet", "quote"):
            txt = re.sub(r"\$[^$]+\$", "xxxxxx", blk[1])
            h += max(1, math.ceil(len(txt) / 31)) * 0.45 + 0.08
        elif isinstance(blk, tuple) and blk[0] == "sub":
            h += 0.45
    return h


def _est_notes_height(q):
    import math
    h = 1.0
    for note in q.notes:
        txt = re.sub(r"\$[^$]+\$", "xxxxxx", note)
        h += max(1, math.ceil(len(txt) / 32)) * 0.45 + 0.10
    if q.caution:
        h += 1.0
    return h


def _cell_add_para(cell, state):
    if not state[0]:
        state[0] = True
        return cell.paragraphs[0]
    return cell.add_paragraph()


def _render_method_in_cell(cell, state, m, mi, compact=False):
    fs = 8.6 if compact else 9.1
    lh = 1.14 if compact else 1.22
    after = 1.0 if compact else 2.0
    eq_half = 15.5 if compact else 17
    mp = _cell_add_para(cell, state)
    fmt_para(mp, before=0 if mi == 1 else (3.0 if compact else 4.0), after=1.6 if compact else 2.0, line=1.14, keep_next=True)
    shade_paragraph(mp, "F1F7F6")
    para_borders(mp, left=(TEAL, 18), space=4)
    mp.paragraph_format.left_indent = Cm(0.22)
    r = mp.add_run(f"解法{mi}　"); set_run_font(r, size=8.2, color=AMBER, bold=True, cn=CN_HEAD, en=EN_HEAD)
    add_inline(mp, m.title, size=9.1 if compact else 9.4, color=NAVY, bold=True, cn=CN_HEAD, en=EN_HEAD)
    tagtxt = "  〔" + " · ".join(m.tags) + "〕"
    r = mp.add_run(tagtxt); set_run_font(r, size=7.1, color=TEAL_D, cn=CN_HEAD, en=EN_HEAD)
    for blk in m.body:
        if isinstance(blk, str):
            p = _cell_add_para(cell, state); fmt_para(p, before=0, after=after, line=lh, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
            add_inline(p, blk, size=fs)
        elif isinstance(blk, tuple) and blk[0] == "eq":
            p = _cell_add_para(cell, state); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            fmt_para(p, before=0.6 if compact else 1.0, after=1.4 if compact else 2.2, line=1.0)
            try:
                add_omml(p, blk[1], half_points=eq_half)
            except Exception:
                add_inline(p, "$" + blk[1] + "$", size=8.8)
        elif isinstance(blk, tuple) and blk[0] == "bullet":
            p = _cell_add_para(cell, state); fmt_para(p, before=0, after=after, line=lh, left=0.30, hanging=0.28, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
            r = p.add_run("• "); set_run_font(r, size=fs, color=TEAL, bold=True)
            add_inline(p, blk[1], size=fs)
        elif isinstance(blk, tuple) and blk[0] == "sub":
            p = _cell_add_para(cell, state); fmt_para(p, before=2, after=1.4, line=1.18, keep_next=True)
            add_inline(p, blk[1], size=9.1, color=TEAL_D, bold=True)
        elif isinstance(blk, tuple) and blk[0] == "quote":
            p = _cell_add_para(cell, state); fmt_para(p, before=1, after=2.4, line=1.2, left=0.08, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
            shade_paragraph(p, "F8FAFC"); para_borders(p, left=(AMBER_B, 12), space=5)
            add_inline(p, blk[1], size=8.6, color=MUTED)


def _render_notes_in_cell(cell, state, q, compact=False):
    fs = 8.4 if compact else 8.9
    lh = 1.14 if compact else 1.22
    after = 1.0 if compact else 2.0
    np_ = _cell_add_para(cell, state); fmt_para(np_, before=3.2 if compact else 5.0, after=1.6 if compact else 2.2, line=1.14, keep_next=True)
    shade_paragraph(np_, LIGHT_AMBER); para_borders(np_, left=(AMBER_B, 18), space=4)
    np_.paragraph_format.left_indent = Cm(0.22)
    r = np_.add_run("方法点评与易错提醒"); set_run_font(r, size=9.2, color=AMBER, bold=True, cn=CN_HEAD, en=EN_HEAD)
    for note in q.notes:
        p = _cell_add_para(cell, state); fmt_para(p, before=0, after=after, line=lh, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
        add_inline(p, note, size=fs)
    if q.caution:
        p = _cell_add_para(cell, state); fmt_para(p, before=1, after=after, line=lh, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
        shade_paragraph(p, "FEF2F2"); para_borders(p, left=(ROSE, 14), space=5)
        add_inline(p, "**易错警示：**" + q.caution, size=fs, color=ROSE)


def add_analysis_section(doc, q):
    # each analysis starts on a new page; 1-column section, then a 2-column table with a central divider
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    set_page(sec)
    set_cols(sec, 1, False)
    p = doc.add_paragraph(); fmt_para(p, before=0, after=5, line=1.1, keep_next=True)
    shade_paragraph(p, LIGHT_TEAL)
    para_borders(p, left=(TEAL, 24), top=("CFEAE5", 4), bottom=("CFEAE5", 4), right=("CFEAE5", 4), space=3)
    p.paragraph_format.left_indent = Cm(0.12); p.paragraph_format.right_indent = Cm(0.08)
    r = p.add_run("多解精析"); set_run_font(r, size=10.5, color=TEAL_D, bold=True, cn=CN_HEAD, en=EN_HEAD)
    r = p.add_run(f"　共 {len(q.methods)} 条路径"); set_run_font(r, size=8.2, color=MUTED, cn=CN_HEAD, en=EN_HEAD)
    r = p.add_run("　｜　先看每一条思路的“入口”，再对照完整步骤"); set_run_font(r, size=8.0, color=MUTED, cn=CN_HEAD, en=EN_HEAD)
    # decide split of method blocks between columns by estimated height
    weights = [_est_block_height(m) for m in q.methods]
    notes_w = (_est_notes_height(q) if (q.notes or q.caution) else 0.0)
    total = sum(weights) + notes_w
    best_k, best_diff = 1, 1e9
    left_w = 0.0
    for k in range(1, len(q.methods) + 1):
        left_w += weights[k - 1]
        # allow k == len(methods): notes go right column (if notes exist); if no notes, k==n means right empty -> avoid
        right_w = total - left_w
        if k == len(q.methods) and not (q.notes or q.caution):
            continue
        diff = abs(left_w - right_w)
        # prefer earlier split on ties
        if diff < best_diff:
            best_diff, best_k = diff, k
    if best_k >= len(q.methods) and not (q.notes or q.caution):
        best_k = max(1, len(q.methods) - 1)
    compact = q.id in {"Q04", "Q33", "Q38", "Q39", "Q43"}
    left_methods = list(enumerate(q.methods[:best_k], start=1))
    right_methods = list(enumerate(q.methods[best_k:], start=best_k + 1))
    if not right_methods:
        # put notes in right column, all methods left (only when notes exist)
        right_notes_only = True
    else:
        right_notes_only = False
    tbl = doc.add_table(rows=1, cols=2); tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_table_borders(tbl); set_table_width(tbl, 17.4, [8.70, 8.70])
    lc, rc = tbl.cell(0, 0), tbl.cell(0, 1)
    for c in (lc, rc):
        cell_margins(c, 0.02, 0.04, 0.0, 0.0)
    # central divider: right border of left cell
    tcPr = lc._tc.get_or_add_tcPr(); borders = OxmlElement("w:tcBorders")
    for side, spec in [("top", ("auto", 0, "nil")), ("left", ("auto", 0, "nil")), ("bottom", ("auto", 0, "nil")), ("right", ("94A3B8", 8, "single"))]:
        el = OxmlElement("w:" + side); el.set(qn("w:val"), spec[2]); el.set(qn("w:sz"), str(spec[1])); el.set(qn("w:space"), "0"); el.set(qn("w:color"), spec[0]); borders.append(el)
    tcPr.append(borders)
    cell_borders(rc, top=("auto", 0, "nil"), left=("auto", 0, "nil"), bottom=("auto", 0, "nil"), right=("auto", 0, "nil"))
    lstate = [False]; rstate = [False]
    # add left padding via paragraph indent for right cell
    for mi, m in left_methods:
        _render_method_in_cell(lc, lstate, m, mi, compact=compact)
    for mi, m in right_methods:
        # first paragraph in right cell gets left indent to separate from divider
        before = len(rc.paragraphs) if rstate[0] else 0
        _render_method_in_cell(rc, rstate, m, mi, compact=compact)
    if q.notes or q.caution:
        # if right column empty (all methods left), notes start right; else notes follow right methods
        if not right_methods:
            pass
        before_count = len(rc.paragraphs)
        _render_notes_in_cell(rc, rstate, q, compact=compact)
    # give right cell content a small left padding by adjusting paragraph left indents? Use cell margin:
    tcPr2 = rc._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for side, val in [("top", 0.02), ("left", 0.26), ("bottom", 0.04), ("right", 0.02)]:
        el = OxmlElement("w:" + side); el.set(qn("w:w"), str(int(val * 567))); el.set(qn("w:type"), "dxa"); mar.append(el)
    tcPr2.append(mar)
    # remove the automatic first empty paragraph if unused
    for c, state in [(lc, lstate), (rc, rstate)]:
        if not state[0]:
            p0 = c.paragraphs[0]; p0._p.getparent().remove(p0._p)


def add_question(doc, q, idx):
    add_question_header(doc, q, idx)
    add_question_box(doc, q)
    # small gap after question box (transparent paragraph)
    sp = doc.add_paragraph(); fmt_para(sp, before=0, after=0, line=1.0); r = sp.add_run(""); set_run_font(r, size=2)
    add_blank_space(doc, q)
    add_figure(doc, q)
    add_answer_strip(doc, q)
    add_analysis_section(doc, q)


# ------------------------------------------------------------------ appendix rendering
def render_appendix(doc, examples, formula_sections):
    # Appendix A
    sec = doc.add_section(WD_SECTION.NEW_PAGE); set_page(sec)
    apply_header_footer(sec, 17.4)
    p = doc.add_paragraph(style="Heading 1"); r = p.add_run("附录 A　方法补遗：以补充例题补足常用方法"); style_heading1(p)
    add_bookmark(p, "appendix_A", 8001)
    intro = ("正题已经覆盖了全国卷圆锥曲线的主要方法，但仍有几种常用工具在近五年全国卷中出现得不多，或只在个别题目中“一闪而过”："
             "抛物线的光学性质、切线方程与切点弦，共焦点/共渐近线曲线系，以及极点极线与调和点列。下面用 4 道补充例题补齐这些方法，"
             "每题仍给出 2—4 条路径与精确图像，供学有余力的同学拓展。")
    ip = doc.add_paragraph(); fmt_para(ip, before=2, after=8, line=1.32, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    add_inline(ip, intro, size=9.8)
    for i, e in enumerate(examples):
        if i > 0:
            sec_n = doc.add_section(WD_SECTION.NEW_PAGE); set_page(sec_n)
        add_question(doc, e, 700 + i)

    # Appendix B formula sheets
    sec = doc.add_section(WD_SECTION.NEW_PAGE); set_page(sec)
    p = doc.add_paragraph(style="Heading 1"); r = p.add_run("附录 B　圆锥曲线公式与二级结论速查"); style_heading1(p)
    add_bookmark(p, "appendix_B", 8002)
    ip = doc.add_paragraph(); fmt_para(ip, before=2, after=8, line=1.3)
    add_inline(ip, "本附录把全书反复用到的公式、结论按“定义与方程—焦点与焦半径—直线与弦—定点定值与最值—拓展工具”整理成表，便于考前回看。使用二级结论时，解答题中应先用一两行说明其来源，再代入使用。", size=9.5)
    for si, (stitle, rows) in enumerate(formula_sections):
        hp = doc.add_paragraph(); fmt_para(hp, before=8 if si else 2, after=3, line=1.15, keep_next=True)
        shade_paragraph(hp, LIGHT_TEAL); para_borders(hp, left=(TEAL, 18), space=4)
        hp.paragraph_format.left_indent = Cm(0.1)
        r = hp.add_run(stitle); set_run_font(r, size=10.0, color=TEAL_D, bold=True, cn=CN_HEAD, en=EN_HEAD)
        t = doc.add_table(rows=1, cols=3); t.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_width(t, 17.4, [3.2, 7.4, 6.8]); no_table_borders(t)
        for j, h in enumerate(["名称/条件", "公式或结论", "说明/适用提醒"]):
            c = t.cell(0, j); cell_shading(c, NAVY); cell_margins(c, 0.07, 0.07, 0.12, 0.12)
            pp = c.paragraphs[0]; fmt_para(pp, before=0, after=0, line=1.0)
            rr = pp.add_run(h); set_run_font(rr, size=8.4, color="FFFFFF", bold=True, cn=CN_HEAD, en=EN_HEAD)
        set_repeat_header(t.rows[0])
        for ri, row in enumerate(rows, start=1):
            rowcells = t.add_row().cells
            for j, val in enumerate(row):
                c = rowcells[j]; cell_shading(c, "F8FAFC" if ri % 2 else "FFFFFF"); cell_margins(c, 0.06, 0.06, 0.10, 0.10)
                pp = c.paragraphs[0]; fmt_para(pp, before=0, after=0, line=1.18, align=WD_ALIGN_PARAGRAPH.LEFT)
                add_inline(pp, val, size=8.3)
    # closing note
    p = doc.add_paragraph(); fmt_para(p, before=10, after=0, line=1.25)
    add_inline(p, "**结语**：圆锥曲线的“多解”，不是把同一件事换几种说法，而是把同一个几何条件翻译成不同的数学语言：定义、坐标、向量、斜率、距离、面积、参数、变换。翻译得越自如，考场上就越能找到那条“少算一点”的路。", size=9.3, color=NAVY)


# ------------------------------------------------------------------ main
QUESTIONS = []
EXAMPLES = []
FORMULAS = []


def build(out_path, only_2026=False):
    global QUESTIONS, EXAMPLES, FORMULAS
    QUESTIONS = load_questions()
    EXAMPLES, FORMULAS = load_appendices()
    if only_2026:
        QUESTIONS = [q for q in QUESTIONS if q.year == 2026]
        EXAMPLES = []
    stats = collect_stats(QUESTIONS, EXAMPLES)
    # regenerate stats chart and cover with the current dataset
    try:
        from make_stats import make_stats_chart
        make_stats_chart(stats, QUESTIONS, EXAMPLES)
        from make_cover import make_cover
        make_cover(stats)
    except Exception as e:
        print("asset generation warning:", type(e).__name__, str(e)[:200])
    doc = setup_document()
    add_cover(doc, stats)
    add_front_matter(doc, stats)
    if EXAMPLES:
        add_indexes(doc, stats, EXAMPLES)
    # body: Part I (all objective questions, years descending), then Part II (all free-response, years descending)
    small_qs = [q for q in QUESTIONS if q.qtype != "解答"]
    big_qs = [q for q in QUESTIONS if q.qtype == "解答"]
    idx = 0
    add_part_divider_one(doc)
    for y in sorted({q.year for q in small_qs}, reverse=True):
        yqs = [q for q in small_qs if q.year == y]
        sec = doc.add_section(WD_SECTION.NEW_PAGE); set_page(sec)
        apply_header_footer(sec, 17.4)
        set_cols(sec, 1, False)
        add_year_header(doc, y, stats, yqs)
        for q in yqs:
            sec = doc.add_section(WD_SECTION.NEW_PAGE); set_page(sec)
            set_cols(sec, 1, False)
            idx += 1
            add_question(doc, q, idx)
    add_part_divider_two(doc)
    for q in big_qs:
        sec = doc.add_section(WD_SECTION.NEW_PAGE); set_page(sec)
        set_cols(sec, 1, False)
        idx += 1
        add_question(doc, q, idx)
    if EXAMPLES or FORMULAS:
        render_appendix(doc, EXAMPLES, FORMULAS)
    # fix section column for final? handled.
    doc.save(str(out_path))
    return stats


if __name__ == "__main__":
    only_2026 = "--test-2026" in sys.argv
    out = ROOT / ("build/test_2026.docx" if only_2026 else "build/近五年高考数学全国卷圆锥曲线多解精析.docx")
    st = build(out, only_2026=only_2026)
    print("saved", out, "questions", len(QUESTIONS), "method_blocks", st["n_methods_blocks"])





