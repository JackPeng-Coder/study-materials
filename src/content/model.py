# -*- coding: utf-8 -*-
"""Content model for the conic-section compilation."""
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
    paper_full: str              # e.g. 2026年普通高等学校招生全国统一考试数学（全国一卷）
    qno: str                     # original question number, e.g. "5" or "文21/理20"
    qtype: str                   # 单选 / 多选 / 填空 / 解答
    score: int
    curve: str                   # 椭圆 / 双曲线 / 抛物线 / 综合
    difficulty: str
    stem: List[Any]              # paragraph blocks
    options: Optional[List[Tuple[str, str]]] = None
    options_twocol: Optional[bool] = None
    answer: str = ""             # inline math allowed
    short_answer: str = ""       # concise answer for the index table
    answer_extra: str = ""       # extra note under answer strip
    display_year: str = ""       # override for appendix entries
    fig: str = ""                # filename inside assets/figures
    fig_caption: str = ""
    blank_cm: float = 3.2
    topics: str = ""
    methods: List[Method] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)   # 方法点评/易错提醒
    caution: str = ""
    source_note: str = ""        # e.g. 文理同题说明 / 命题瑕疵说明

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
    ("M01", "定义法", "回归椭圆、双曲线、抛物线的定义，把“到焦点距离”与“到准线/另一焦点距离”互相转化。", "涉及焦点、准线、焦半径、最值转化时优先考虑。"),
    ("M02", "焦半径、焦点弦与极坐标", "用焦半径公式、焦点弦长公式或圆锥曲线统一极坐标方程，把长度化为单个角参数的函数。", "焦点弦、过焦点的线段、焦点距离比值问题。"),
    ("M03", "焦点三角形", "在△PF₁F₂中用余弦定理、正弦定理、面积公式及中线公式，把焦点距离整体求解。", "焦点三角形、离心率、∠F₁PF₂、|OP|等问题。"),
    ("M04", "平面几何法", "相似、中位线、垂直平分线、圆幂、切线长、勾股定理等几何关系的直接运用。", "图形中有明显中点、切线、垂直、等腰等结构时。"),
    ("M05", "第三定义与斜率性质", "利用椭圆/双曲线顶点斜率积、弦中点斜率关系、斜率之和/积为定值等“二级结论”。", "斜率积、斜率和、定点弦、中点弦问题。"),
    ("M06", "待定系数法", "设标准方程，由焦点、顶点、离心率、过点等条件列方程求基本量 a、b、c、p。", "求圆锥曲线标准方程、基本量关系。"),
    ("M07", "设线联立·韦达定理", "设直线方程联立曲线，借韦达定理“设而不求”，把目标量化为两根和与积。", "直线与圆锥曲线相交的通用通法。"),
    ("M08", "设点与参数方程", "设曲线上点的坐标或参数（如抛物线参数 t、椭圆参数 θ），用点的坐标直接表示条件。", "点在曲线上、动点、参数化证明。"),
    ("M09", "点差法与中点弦", "把两点坐标代入曲线方程作差，得到弦中点与斜率的关系；核心是中点弦方程。", "弦中点、中点弦存在性、斜率与中点互求。"),
    ("M10", "齐次化与斜率关系", "平移使定点成为原点，齐次化曲线方程；或把斜率条件直接转化为两根和、积的关系。", "斜率之和/积为定值、两直线斜率对称、同构式。"),
    ("M11", "向量法", "用坐标向量、数量积、共线、模长与夹角公式翻译几何条件。", "垂直、共线、角度、长度、轨迹条件。"),
    ("M12", "三角换元与三角恒等", "用椭圆/双曲线参数方程或三角换元，将代数目标化为三角函数求最值。", "椭圆上的最值、距离、角度、离心率。"),
    ("M13", "轨迹法", "相关点法、交轨法、参数消元，由动点满足的几何条件求轨迹方程并讨论范围。", "求轨迹方程、曲线类型判断、新定义曲线。"),
    ("M14", "坐标变换与仿射", "平移、旋转、双曲坐标、椭圆化圆、反演等变换，把问题化为更标准的图形。", "复杂轨迹、对称中心、面积不变量、共渐近线结构。"),
    ("M15", "曲线系与直线系", "用共渐近线双曲线系、平行直线系、过交点的曲线系方程简化待定参数。", "已知渐近线或公共交点、求曲线/直线方程。"),
    ("M16", "极点极线与完全四边形", "用极点极线、自极三角形、调和点列解释定点定直线背景（拓展，正式作答需转化为代数证明）。", "定点、定直线、切点弦、完全四边形结构。"),
    ("M17", "基本不等式与柯西", "用均值不等式、柯西不等式或配方求最值，注意等号成立条件。", "最值、取值范围、周长/面积下界。"),
    ("M18", "函数与导数法", "把目标量表示为单变量函数，用单调性、导数或二次函数求值域与最值。", "角度差、面积、距离的最值。"),
    ("M19", "几何最值与距离转化", "利用圆、三角不等式、点到直线距离、对称点等几何模型求最值。", "圆上动点、椭圆上动点、距离和/差最值。"),
    ("M20", "判别式与根的分布", "联立消元后考查判别式、根的符号与范围，保证交点存在、个数或位置满足要求。", "相交、相切、交点个数、参数范围。"),
    ("M21", "特殊值/特殊位置法", "取特殊点、特殊斜率、特殊位置或利用相似缩放，快速排除或验证。", "选择题、填空题、开放题、检验答案。"),
    ("M22", "排除、估算与选项验证", "结合选项特征、范围估算、量纲与对称性排除错误选项。", "单选题快速求解、选项检验。"),
    ("M23", "反例与构造法", "构造满足条件的具体图形/数值否定选项，或构造满足要求的例子完成开放题。", "多选判断、存在性问题、开放题。"),
    ("M24", "数列与解析几何综合", "把几何构造翻译成递推关系，用等比/等差数列、参数变换和不变量处理。", "解析几何与数列、递推、面积不变量综合题。"),
    ("M25", "光学性质与切线法", "利用抛物线/椭圆的光学性质、切线方程、切点弦方程处理切线、反射、切点弦问题（补充例题）。", "切线、反射、切点弦、光学性质。"),
    ("M26", "面积法", "坐标面积公式、铅垂高×水平宽、等积变形、分割补形，把面积条件化为坐标关系。", "三角形面积、面积比、面积最值。"),
]
METHOD_NAMES = {c: n for c, n, _, _ in METHODS}
METHOD_DESC = {c: d for c, _, d, _ in METHODS}
METHOD_USE = {c: u for c, _, _, u in METHODS}


def Q(label, tags):
    return label
