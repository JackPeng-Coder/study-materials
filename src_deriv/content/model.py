# -*- coding: utf-8 -*-
"""Content model for the function-and-derivative compilation."""
from dataclasses import dataclass, field
from typing import List, Tuple, Any, Optional

# A paragraph body is a list whose items are:
#   str                      -> normal paragraph with inline math $...$
#   ("eq", latex)            -> centered display equation
#   ("bullet", str)           -> bullet paragraph
#   ("sub", str)             -> small sub-heading inside a method
#   ("quote", str)           -> highlighted note paragraph


@dataclass
class Method:
    title: str
    tags: List[str]
    body: List[Any] = field(default_factory=list)


@dataclass
class Question:
    id: str                      # Q01 ...
    year: int
    paper: str                   # short paper name, e.g. 全国一卷
    paper_full: str              # full paper name
    qno: str                     # original question number, e.g. "5" or "文7/理6"
    qtype: str                   # 单选 / 多选 / 填空 / 解答
    score: int
    curve: str                   # 板块：切线 / 单调性 / 极值最值 / 零点 / 不等式 / 抽象函数 / 综合
    difficulty: str
    stem: List[Any]              # paragraph blocks
    options: Optional[List[Tuple[str, str]]] = None
    options_twocol: Optional[bool] = None
    answer: str = ""             # inline math allowed
    short_answer: str = ""       # concise answer for the index table
    answer_extra: str = ""       # extra note under answer strip
    display_year: str = ""       # override for appendix entries
    fig: str = ""                # filename inside assets_deriv/figures
    fig_caption: str = ""
    blank_cm: float = 3.2
    topics: str = ""
    methods: List[Method] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)   # 方法点评/易错提醒
    caution: str = ""
    source_note: str = ""        # e.g. 文理同题说明

    @property
    def label(self):
        return f"{self.id}"

    @property
    def header_right(self):
        return f"{self.year} · {self.paper} · 第{self.qno}题"

    @property
    def method_codes(self):
        seen = []
        for m in self.methods:
            for t in m.tags:
                if t not in seen:
                    seen.append(t)
        return seen


# ---------------- method taxonomy ----------------
METHODS = [
    ("M01", "导数定义与切线方程", "求导后由点斜式写切线；牢记“在点处切线”与“过点切线”的区别。", "已知切点或要求在点处的切线方程。"),
    ("M02", "过点切线与公切线", "设切点坐标，用斜率与点重合列方程；公切线问题分别设两切点，联立斜率与截距。", "过曲线外一点作切线、两曲线公切线、切线条数。"),
    ("M03", "导数与单调性", "解 $f'(x)>0$ 与 $f'(x)<0$，结合定义域写出单调区间；注意导数恒为零的孤立点不影响严格单调。", "判断或证明单调性、求单调区间、由单调求参数。"),
    ("M04", "含参单调性分类讨论", "求导后因式分解，按参数正负、零点是否存在及零点大小分类列表。", "含参函数的单调性讨论。"),
    ("M05", "极值点与最值", "极值点须满足导数变号；闭区间最值比较极值与端点，开区间最值结合单调性与极限。", "求极值、最值，已知极值点反求参数。"),
    ("M06", "零点个数与存在性", "单调区间上结合端点函数值或极限，用零点存在定理判定零点个数；极值符号是关键。", "零点个数、零点所在区间、方程实根个数。"),
    ("M07", "分离参数与值域", "把参数移到不等式或方程一侧，转化为 $a\\geqslant g(x)$、$a=g(x)$ 的值域或水平线交点问题。", "参数取值范围、方程根的个数、恒成立问题。"),
    ("M08", "构造函数与比较大小", "作差或作商构造函数，利用导数判断单调性，把函数值比较转化为自变量比较。", "比较数的大小、证明函数值不等。"),
    ("M09", "不等式证明：差函数最值", "移项构造差函数，求导后证明最小值非负；必要时多次求导或再次因式分解。", "单变量不等式证明、函数值不小于某值。"),
    ("M10", "切线放缩与常用不等式", "用 $e^x\\geqslant x+1$、$\\ln x\\leqslant x-1$、$\\sin x<x$、$\\cos x\\geqslant1-\\frac{x^2}{2}$ 等切线放缩简化证明。", "指对混合不等式、数列放缩、比较大小。"),
    ("M11", "隐零点与整体代换", "设 $f'(x_0)=0$ 但无法显式解出，利用 $e^{x_0}$ 与 $\\ln x_0$ 的关系整体代换。", "导数为超越方程、最值中含隐零点。"),
    ("M12", "极值点偏移与对称构造", "构造 $F(x)=f(x_0+x)-f(x_0-x)$ 或比较 $f(2x_0-x)$ 与 $f(x)$，判断两零点相对极值点的位置。", "两零点之和或积的范围、极值点偏移。"),
    ("M13", "同构与结构识别", "把方程或不等式整理成 $F(u)\\geqslant F(v)$ 的形式，利用同一个外层函数的单调性。", "指对不同构、双变量不等式、方程根的关系。"),
    ("M14", "必要条件探路", "用端点值、特殊值、极限或二阶导数先确定参数的必要范围，再证明其充分。", "恒成立求参、端点取等、选择题排除。"),
    ("M15", "端点效应与高阶判别", "在区间端点处比较函数值与一阶、二阶导数，判断参数临界值；临界情形单独验证。", "端点处取最值、参数刚好在边界、临界参数排除。"),
    ("M16", "多次求导与凹凸性", "当 $f'$ 符号不明时继续求导，借 $f''$ 或 $f'''$ 的符号判断 $f'$ 的单调性。", "导数含超越式、无法直接因式分解。"),
    ("M17", "换元与参数化", "令 $t=e^x$、$t=\\sqrt{x}$、$t=\\cos x$ 等，把超越函数化为有理或二次函数。", "结构重复、指数对数同现、根式不等式。"),
    ("M18", "分式化简与配凑", "通分、分离常数、配方或因式分解，把目标化成若干正项之和或积。", "分式函数、公切线、同构前的整理。"),
    ("M19", "数形结合与图象交点", "画出函数图象、切线、渐近线，借凹凸性与交点个数列条件。", "方程根的个数、公切线、恒成立。"),
    ("M20", "抽象函数与函数方程", "赋值求出特殊点函数值，构造满足条件的模型函数，或由集合、范围的语言反推性质。", "抽象函数、新定义函数、函数方程。"),
    ("M21", "对称性与周期性", "由 $f(a+x)=f(a-x)$、$f(x)+f(2a-x)=C$ 等识别对称轴、对称中心与周期。", "抽象函数对称、三次函数中心、曲线轴对称。"),
    ("M22", "选项验证与特殊值排除", "代入特殊点、特殊参数或构造反例排除选项；对多选逐项给出判断依据。", "单选、多选、参数临界值检验。"),
    ("M23", "数列放缩与求和", "把通项放缩为可裂项或等比求和的形式，再求和证明数列不等式。", "导数背景下的数列求和不等式。"),
    ("M24", "微分方程背景构造", "由 $f'(x)+g(x)f(x)$ 联想 $(e^{G(x)}f(x))'$，由对称、积分关系构造辅助函数。", "抽象导数关系、积分型对称、构造原函数。"),
]
METHOD_NAMES = {c: n for c, n, _, _ in METHODS}
METHOD_DESC = {c: d for c, _, d, _ in METHODS}
METHOD_USE = {c: u for c, _, _, u in METHODS}


def Q(label, tags):
    return label
