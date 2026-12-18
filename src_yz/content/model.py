# -*- coding: utf-8 -*-
"""Content model for the 'selected hard questions' compilation."""
from dataclasses import dataclass, field
from typing import List, Tuple, Any, Optional


@dataclass
class Method:
    title: str
    tags: List[str]
    body: List[Any] = field(default_factory=list)


@dataclass
class Question:
    id: str
    year: int
    paper: str
    paper_full: str
    qno: str
    qtype: str
    score: int
    curve: str
    difficulty: str
    stem: List[Any]
    options: Optional[List[Tuple[str, str]]] = None
    options_twocol: Optional[bool] = None
    answer: str = ""
    short_answer: str = ""
    answer_extra: str = ""
    display_year: str = ""
    fig: str = ""
    fig_caption: str = ""
    blank_cm: float = 3.2
    topics: str = ""
    methods: List[Method] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)
    caution: str = ""
    source_note: str = ""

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


METHODS = [
    ("M01", "数形结合与图象法", "画出函数、曲线或几何图形，把方程、不等式、交点个数转化为图形位置关系。", "交点个数、方程根、取值范围、抽象函数示意图。"),
    ("M02", "坐标法与向量法", "建立坐标系，用坐标、向量数量积、模长、夹角把几何关系代数化。", "圆与直线、向量最值、立体几何中的垂直与长度。"),
    ("M03", "球与多面体模型", "抓球心、截面圆、外接球补形（长方体/正方体）、球面距离与勾股关系。", "球内接多面体、棱与球面公共点、圆柱内切球。"),
    ("M04", "解三角形", "正弦定理、余弦定理、面积公式与角平分线定理，边角互化。", "三角形中的边、角、面积、角平分线。"),
    ("M05", "三角恒等变换与图象性质", "和差倍角、辅助角、周期、对称轴、单调区间与特殊点求解析式。", "三角函数求值、图象交点、由图象求参数。"),
    ("M06", "数列递推与通项", "由递推构造等差/等比数列，或求特征根、周期，写出通项。", "数列递推、周期数列、等比数列片段。"),
    ("M07", "数列求和与放缩", "分组求和、错位相减、裂项相消、周期分组。", "前 n 项和、周期求和、放缩比较。"),
    ("M08", "概率模型与独立事件", "把随机试验分解为独立事件、互斥事件，用乘法/加法公式与二项分布。", "至少、至多、独立重复试验、传递信道。"),
    ("M09", "分布列、期望与决策", "求随机变量分布列或直接用期望线性性；比较两种方案的期望/概率并作决策。", "期望、决策问题、方案比较。"),
    ("M10", "计数原理与排列组合", "分类加法、分步乘法、排列组合、捆绑/插空、排除法、棋盘/指派计数。", "选法数、配对、指派、网格选格。"),
    ("M11", "古典概型与条件概率", "确定样本空间与有利事件，按有序/无序计数或用条件概率公式。", "摸球、取数、卡片比赛、条件概率。"),
    ("M12", "抽象函数与赋值", "令 x,y 取 0、1 等特殊值，求 f(0)、f(1) 或递推式，再构造模型函数。", "函数方程、抽象函数求和、抽象函数性质。"),
    ("M13", "函数性质（奇偶、周期、对称）", "用奇偶性、周期性、对称轴/对称中心互相转化，求参数与函数值。", "奇偶函数参数、周期求和、方程交点。"),
    ("M14", "新定义与构造证明", "读懂新定义，记位置为下标，构造满足条件的 4 项等差数列分组或标准模板。", "新定义数列、可分数列、构造性证明。"),
    ("M15", "不等式与最值", "基本不等式、判别式、配方、切线放缩、二次函数求最值。", "参数最值、取值范围、概率中的最值。"),
    ("M16", "对称与整体代换", "令 s=x+y、p=xy 或整体换元，把多变量问题化为一元二次/函数问题。", "对称不等式、多元条件、平均/方差。"),
    ("M17", "特殊值、排除与估算", "代特殊值、画特殊位置、量级估算、选项排除，快速锁定答案。", "选择题、多选题、填空题临界检验。"),
    ("M18", "数学归纳法与反证", "用归纳法证明递推下界/构造结论，或反设后推出矛盾。", "数列下界、存在性、新定义证明。"),
    ("M19", "分类讨论与补集", "按位置、符号、参数或起点模 3 分类，不重不漏；补集思想排除不合情形。", "零点、方程、同余分类、排列分类。"),
    ("M20", "解析几何与轨迹", "圆、椭圆、双曲线、曲线的方程与几何性质；参数法求交点与最值。", "圆的弦长、轨迹方程、曲线位置关系。"),
    ("M21", "状态转移与马尔可夫链", "用“当前状态到下一状态”的转移概率列一阶递推，构造等比或矩阵求通项。", "投篮/传球/比赛等状态递推问题。"),
    ("M22", "组合极值与指派", "在计数约束下，用逐行调整、行列常数变换、构造法或枚举求最大和/最优匹配。", "方格表选数、指派、最优方案。"),
]
METHOD_NAMES = {c: n for c, n, _, _ in METHODS}
METHOD_DESC = {c: d for c, _, d, _ in METHODS}
METHOD_USE = {c: u for c, _, _, u in METHODS}


def Q(label, tags):
    return label
