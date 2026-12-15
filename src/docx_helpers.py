# -*- coding: utf-8 -*-
"""Low-level helpers for building the DOCX with python-docx + OMML."""
import re
import copy
from lxml import etree
import latex2mathml.converter as l2m
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL, WD_ROW_HEIGHT_RULE
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.oxml.ns import qn, nsdecls
from docx.oxml import OxmlElement, parse_xml
from PIL import Image

MML2OMML = r"C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL"
_XSLT = etree.XSLT(etree.parse(MML2OMML))
_OMML_CACHE = {}
_LATEX_CACHE = {}

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"


def _omml_for(latex):
    if latex in _OMML_CACHE:
        return copy.deepcopy(_OMML_CACHE[latex])
    mml = l2m.convert(latex)
    om = _XSLT(etree.fromstring(mml.encode("utf-8")))
    root = copy.deepcopy(om.getroot())
    _OMML_CACHE[latex] = root
    return copy.deepcopy(root)


def _set_omml_size(om, half_points):
    """Insert w:rPr with sz into every m:r."""
    for r in om.iter("{%s}r" % M_NS):
        # remove existing w:rPr
        for rp in r.findall("{%s}rPr" % W_NS):
            r.remove(rp)
        rpr = etree.Element("{%s}rPr" % W_NS)
        sz = etree.SubElement(rpr, "{%s}sz" % W_NS); sz.set("{%s}val" % W_NS, str(int(half_points)))
        szcs = etree.SubElement(rpr, "{%s}szCs" % W_NS); szcs.set("{%s}val" % W_NS, str(int(half_points)))
        t = r.find("{%s}t" % M_NS)
        if t is not None:
            r.insert(list(r).index(t), rpr)
        else:
            r.append(rpr)
    # ctrlPr sizes
    for cp in om.iter("{%s}ctrlPr" % M_NS):
        pass


def add_omml(paragraph, latex, half_points=19):
    om = _omml_for(latex)
    _set_omml_size(om, half_points)
    paragraph._p.append(om)
    return om


def set_run_font(run, size=10.5, color="1F2937", bold=False, italic=False, cn="宋体", en="Times New Roman"):
    run.font.name = en
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor.from_string(color)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts"); rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), en)
    rFonts.set(qn("w:hAnsi"), en)
    rFonts.set(qn("w:eastAsia"), cn)
    rFonts.set(qn("w:cs"), en)


# Inline markup: **bold**, $math$, ^^sup?^^ (not used)
_TOKEN_RE = re.compile(r"(\*\*.+?\*\*|\$[^$]+\$)")


def add_inline(paragraph, text, size=10.5, color="1F2937", cn="宋体", en="Times New Roman",
               bold=False, italic=False, math_size=None):
    """Add inline text with **bold** and $latex$ support."""
    if math_size is None:
        math_size = size
    parts = _TOKEN_RE.split(text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) >= 4:
            add_inline(paragraph, part[2:-2], size=size, color=color, cn=cn, en=en, bold=True, italic=italic, math_size=math_size)
        elif part.startswith("$") and part.endswith("$") and len(part) >= 2:
            latex = part[1:-1]
            try:
                add_omml(paragraph, latex, half_points=int(round(math_size * 2)))
            except Exception as e:
                # fallback literal text
                r = paragraph.add_run(latex)
                set_run_font(r, size=size, color="B42318", bold=bold, italic=True, cn=cn, en="Cambria Math")
        else:
            r = paragraph.add_run(part)
            set_run_font(r, size=size, color=color, bold=bold, italic=italic, cn=cn, en=en)
    return paragraph


def fmt_para(p, align=None, before=0, after=0, line=None, line_rule=None, left=0, first=0, hanging=None,
             keep_next=False, keep_together=False, widow=True):
    pf = p.paragraph_format
    if align is not None:
        p.alignment = align
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if line is not None:
        pf.line_spacing = line
    pf.left_indent = Cm(left)
    if hanging is not None:
        pf.first_line_indent = Cm(-hanging)
    elif first:
        pf.first_line_indent = Cm(first)
    pf.keep_with_next = keep_next
    pf.keep_together = keep_together
    pf.widow_control = widow
    return p


def shade_paragraph(p, fill):
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), fill)
    pPr.append(shd)


def _border_el(tag, color, sz=8, space=4, val="single"):
    el = OxmlElement(tag)
    el.set(qn("w:val"), val); el.set(qn("w:sz"), str(sz)); el.set(qn("w:space"), str(space)); el.set(qn("w:color"), color)
    return el


def para_borders(p, bottom=None, top=None, left=None, right=None, space=4):
    pPr = p._p.get_or_add_pPr()
    pBdr = pPr.find(qn("w:pBdr"))
    if pBdr is None:
        pBdr = OxmlElement("w:pBdr")
        # pBdr must come after numPr/spacing? Word tolerant; append before shd
        pPr.append(pBdr)
    for side, spec in [("top", top), ("left", left), ("bottom", bottom), ("right", right)]:
        if spec:
            color, sz = spec
            pBdr.append(_border_el("w:" + side, color, sz, space))


def para_left_bar(p, color="0F766E", sz=24, space=8):
    para_borders(p, left=(color, sz), space=space)


def cell_shading(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def cell_borders(cell, top=None, left=None, bottom=None, right=None, insideH=None, insideV=None):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = tcPr.find(qn("w:tcBorders"))
    if borders is None:
        borders = OxmlElement("w:tcBorders"); tcPr.append(borders)
    for side, spec in [("top", top), ("left", left), ("bottom", bottom), ("right", right), ("insideH", insideH), ("insideV", insideV)]:
        if spec:
            color, sz, val = spec
            borders.append(_border_el("w:" + side, color, sz, 0, val))


def cell_margins(cell, top=0.16, bottom=0.16, left=0.24, right=0.24):
    tcPr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for side, val in [("top", top), ("left", left), ("bottom", bottom), ("right", right)]:
        el = OxmlElement("w:" + side); el.set(qn("w:w"), str(int(val * 567))); el.set(qn("w:type"), "dxa"); mar.append(el)
    tcPr.append(mar)


def set_table_width(table, width_cm, col_widths_cm=None):
    tblPr = table._tbl.tblPr
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW"); tblPr.append(tblW)
    tblW.set(qn("w:w"), str(int(width_cm * 567))); tblW.set(qn("w:type"), "dxa")
    layout = OxmlElement("w:tblLayout"); layout.set(qn("w:type"), "fixed"); tblPr.append(layout)
    if col_widths_cm:
        for row in table.rows:
            for idx, w in enumerate(col_widths_cm):
                if idx < len(row.cells):
                    row.cells[idx].width = Cm(w)


def no_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for side in ["top", "left", "bottom", "right", "insideH", "insideV"]:
        el = OxmlElement("w:" + side); el.set(qn("w:val"), "nil"); borders.append(el)
    tblPr.append(borders)


def set_cell_width(cell, cm):
    cell.width = Cm(cm)
    tcPr = cell._tc.get_or_add_tcPr()
    tcW = tcPr.find(qn("w:tcW"))
    if tcW is None:
        tcW = OxmlElement("w:tcW"); tcPr.append(tcW)
    tcW.set(qn("w:w"), str(int(cm * 567))); tcW.set(qn("w:type"), "dxa")


def row_height(row, cm, rule="exact"):
    row.height = Cm(cm)
    row.height_rule = WD_ROW_HEIGHT_RULE.EXACTLY if rule == "exact" else WD_ROW_HEIGHT_RULE.AT_LEAST


def set_repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader"); el.set(qn("w:val"), "true"); trPr.append(el)


def prevent_row_split(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:cantSplit"); el.set(qn("w:val"), "true"); trPr.append(el)


def set_cols(section, num=1, sep=False, space_cm=0.65):
    sectPr = section._sectPr
    cols = sectPr.xpath("./w:cols")
    if not cols:
        cols = [OxmlElement("w:cols")]; sectPr.append(cols[0])
    col = cols[0]
    col.set(qn("w:num"), str(num))
    col.set(qn("w:space"), str(int(space_cm * 567)))
    col.set(qn("w:sep"), "1" if sep else "0")
    col.set(qn("w:equalWidth"), "1")


def set_page(section, landscape=False, top=1.9, bottom=1.7, left=1.8, right=1.8, header=0.9, footer=0.9):
    if landscape:
        section.orientation = WD_ORIENT.LANDSCAPE
        section.page_width = Cm(29.7); section.page_height = Cm(21.0)
    else:
        section.orientation = WD_ORIENT.PORTRAIT
        section.page_width = Cm(21.0); section.page_height = Cm(29.7)
    section.top_margin = Cm(top); section.bottom_margin = Cm(bottom)
    section.left_margin = Cm(left); section.right_margin = Cm(right)
    section.header_distance = Cm(header); section.footer_distance = Cm(footer)


def add_bookmark(paragraph, name, bid):
    start = OxmlElement("w:bookmarkStart"); start.set(qn("w:id"), str(bid)); start.set(qn("w:name"), name)
    end = OxmlElement("w:bookmarkEnd"); end.set(qn("w:id"), str(bid))
    paragraph._p.insert(0, start)
    paragraph._p.append(end)


def _field_run(kind, instr=None):
    r = OxmlElement("w:r")
    if kind == "begin":
        fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), "begin"); fc.set(qn("w:dirty"), "true"); r.append(fc)
    elif kind == "separate":
        fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), "separate"); r.append(fc)
    elif kind == "end":
        fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), "end"); r.append(fc)
    elif kind == "instr":
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = instr; r.append(it)
    return r


def add_field(paragraph, instr, placeholder="1", size=9, color="6B7280", bold=False, cn="宋体", en="Times New Roman"):
    r1 = _field_run("begin"); paragraph._p.append(r1)
    r2 = _field_run("instr", instr); paragraph._p.append(r2)
    r3 = _field_run("separate"); paragraph._p.append(r3)
    r = paragraph.add_run(placeholder); set_run_font(r, size=size, color=color, bold=bold, cn=cn, en=en)
    r4 = _field_run("end"); paragraph._p.append(r4)


def add_pageref(paragraph, bookmark, placeholder="00", size=8.5, color="1F2937", bold=False):
    # simple field via begin/instr/separate/run/end, keeping run formatting
    r1 = _field_run("begin"); paragraph._p.append(r1)
    r2 = _field_run("instr", f" PAGEREF {bookmark} \\h "); paragraph._p.append(r2)
    r3 = _field_run("separate"); paragraph._p.append(r3)
    r = paragraph.add_run(placeholder); set_run_font(r, size=size, color=color, bold=bold)
    r4 = _field_run("end"); paragraph._p.append(r4)


def add_toc_field(paragraph, instr=r' TOC \o "1-1" \h \z \u '):
    r1 = _field_run("begin"); paragraph._p.append(r1)
    r2 = _field_run("instr", instr); paragraph._p.append(r2)
    r3 = _field_run("separate"); paragraph._p.append(r3)
    r = paragraph.add_run("打开文档后按 Ctrl+A、F9 可更新目录；本文件已由 Word 预更新。")
    set_run_font(r, size=9.5, color="6B7280")
    r4 = _field_run("end"); paragraph._p.append(r4)


def add_page_number_footer(section, left_text="近五年高考数学全国卷 · 圆锥曲线多解精析", right_text="2022—2026"):
    footer = section.footer
    footer.is_linked_to_previous = False
    p = footer.paragraphs[0]
    p.text = ""
    fmt_para(p, before=0, after=0)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_field(p, " PAGE ", "1", size=8.5, color="6B7280")
    r = p.add_run(" / "); set_run_font(r, size=8.5, color="9CA3AF")
    add_field(p, " NUMPAGES ", "1", size=8.5, color="6B7280")
    para_borders(p, top=("D1D5DB", 4), space=4)
    header = section.header
    header.is_linked_to_previous = False
    hp = header.paragraphs[0]
    hp.text = ""
    fmt_para(hp, before=0, after=0)
    # tab stops right
    from docx.enum.text import WD_TAB_ALIGNMENT
    hp.paragraph_format.tab_stops.add_tab_stop(Cm(17.4), WD_TAB_ALIGNMENT.RIGHT)
    r = hp.add_run(left_text); set_run_font(r, size=8, color="6B7280", cn="微软雅黑", en="Microsoft YaHei")
    r = hp.add_run("\t" + right_text); set_run_font(r, size=8, color="6B7280", cn="微软雅黑", en="Microsoft YaHei")
    para_borders(hp, bottom=("D1D5DB", 4), space=2)


def clear_header_footer(section):
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False
    for p in list(section.header.paragraphs):
        p._p.getparent().remove(p._p)
    for p in list(section.footer.paragraphs):
        p._p.getparent().remove(p._p)
    # need at least one empty paragraph? leave empty
    section.header.add_paragraph("")
    section.footer.add_paragraph("")


def add_picture_fit(paragraph, path, max_w=15.6, max_h=10.2):
    w, h = Image.open(path).size
    aspect = w / h
    width_cm = min(max_w, max_h * aspect)
    height_cm = width_cm / aspect
    run = paragraph.add_run()
    run.add_picture(str(path), width=Cm(width_cm), height=Cm(height_cm))
    return width_cm, height_cm


def set_table_cell_vertical(cell, val="center"):
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER if val == "center" else WD_ALIGN_VERTICAL.TOP


def add_tab_stops(paragraph, stops):
    for pos_cm, align in stops:
        paragraph.paragraph_format.tab_stops.add_tab_stop(Cm(pos_cm), align)


def keep_table_together(table):
    for row in table.rows:
        prevent_row_split(row)
