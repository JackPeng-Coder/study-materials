# -*- coding: utf-8 -*-
"""2023 年全国卷选填压轴与解答压轴（11 题）。"""
from .model import Question, Method

QUESTIONS = [
    Question(
        id="Q18", year=2023, paper="全国乙卷（文）", paper_full="2023年普通高等学校招生全国统一考试数学（全国乙卷·文科）",
        qno="16", qtype="填空", score=5, curve="立体几何", difficulty="中档",
        stem=[
            r"已知点 $S,A,B,C$ 均在半径为 $2$ 的球面上，$\triangle ABC$ 是边长为 $3$ 的等边三角形，$SA\perp$ 平面 $ABC$，则 $SA=$ $\underline{\qquad\qquad}$。",
        ],
        answer=r"$2$", short_answer=r"$2$", fig="q18.png",
        fig_caption=r"等边三角形 $ABC$ 外接圆半径 $r=\sqrt3$，球心 $O$ 到平面 $ABC$ 的距离 $OM=1$；$S$ 在过 $A$ 的垂线上，$OA=OS=R=2$",
        blank_cm=3.0, topics="球的截面；外接球；线面垂直；勾股定理",
        methods=[
            Method("截面 + 球心：等边三角形外心与球心连线垂直于底面", ["M03", "M04", "M02"], [
                r"等边 $\triangle ABC$ 边长为 $3$，其外接圆半径",
                ("eq", r"r=\frac{3}{\sqrt3}=\sqrt3."),
                r"设 $M$ 为 $\triangle ABC$ 的外心。球心 $O$ 在过 $M$ 且垂直于平面 $ABC$ 的直线上，且",
                ("eq", r"OM=\sqrt{R^2-r^2}=\sqrt{4-3}=1."),
                r"又 $SA\perp$ 平面 $ABC$，故 $S$ 在过 $A$ 且垂直于平面 $ABC$ 的直线上。取坐标：$M$ 为原点，平面 $ABC$ 为 $z=0$，令 $O(0,0,1)$，$A(\sqrt3,0,0)$（$MA=\sqrt3$），则 $S(\sqrt3,0,h)$，其中 $h=SA$。",
                r"由 $S$ 在球面上，$OS=2$：",
                ("eq", r"(\sqrt3)^2+(h-1)^2=4\Longrightarrow (h-1)^2=1\Longrightarrow h=2\ \text{或}\ h=0."),
                r"$h=0$ 时 $S=A$，与 $S,A$ 为不同点（且 $SA\perp$ 平面）不合，故 $SA=2$。",
            ]),
            Method("补形/截面法：过 $O,A,S$ 的轴截面", ["M03", "M01"], [
                r"作过球心 $O$、$A$、$S$ 的截面。$SA$ 与 $OM$ 都垂直于底面，故 $SA\parallel OM$；$A,M$ 在底面内，$AM=r=\sqrt3$。设 $SA=h$，$OM=1$。",
                r"沿截面方向看，$O,S$ 两点间的距离为球的半径 $R=2$，水平距离为 $AM=\sqrt3$。若 $S$ 与 $O$ 分居底面两侧，则 $OS^2=AM^2+(h+1)^2>3+1=4$，矛盾；故 $S$ 与 $O$ 同侧，竖直距离为 $h-1$（取 $h>1$；解得后检验）。于是",
                ("eq", r"AM^2+(h-1)^2=R^2\Longrightarrow 3+(h-1)^2=4\Longrightarrow h=2\ \text{或}\ h=0."),
                r"$h=0$ 时 $S=A$，舍去。故 $SA=2$。",
            ]),
        ],
        notes=[
            r"**方法点评**：球内接多面体的核心是“球心在底面外接圆圆心的法线上”。求 $OM$ 后用勾股，再把 $S$ 放到过 $A$ 的同一条法线方向，用 $OS=R$ 列方程。",
            r"**易错提醒**：$AM$ 是底面外接圆半径 $\sqrt3$，不是等边三角形的高 $\frac{3\sqrt3}2$；解出 $h=0$ 对应 $S=A$，必须舍去。",
        ],
    ),

    Question(
        id="Q19", year=2023, paper="全国乙卷（理）", paper_full="2023年普通高等学校招生全国统一考试数学（全国乙卷·理科）",
        qno="12", qtype="单选", score=5, curve="解析几何", difficulty="较难",
        stem=[
            r"已知 $\odot O$ 的半径为 $1$，直线 $PA$ 与 $\odot O$ 相切于点 $A$，直线 $PB$ 与 $\odot O$ 交于 $B,C$ 两点，$D$ 为 $BC$ 的中点。若 $|PO|=\sqrt2$，则 $\overrightarrow{PA}\cdot\overrightarrow{PD}$ 的最大值为（　　）",
        ],
        options=[("A", r"$\dfrac12+\dfrac{\sqrt2}2$"), ("B", r"$\dfrac12+\sqrt2$"), ("C", r"$1+\sqrt2$"), ("D", r"$2+\sqrt2$")],
        options_twocol=False,
        answer="A", short_answer=r"$\frac12+\frac{\sqrt2}{2}$", fig="q19.png",
        fig_caption=r"$D$ 为弦 $BC$ 中点，故 $OD\perp PB$，$D$ 在以 $OP$ 为直径的圆上；$P=(\sqrt2,0)$，$A=(\sqrt2/2,\sqrt2/2)$",
        blank_cm=3.2, topics="圆的切线；垂径定理；向量数量积；参数法",
        methods=[
            Method("坐标 + 参数圆：$D$ 在以 $OP$ 为直径的圆上", ["M20", "M02", "M05"], [
                r"取 $O(0,0)$，$P(\sqrt2,0)$。由 $PA$ 与 $\odot O$ 相切于 $A$，$OA\perp PA$，$OA=1$，$OP=\sqrt2$，故 $PA=1$，且 $\angle AOP=45^\circ$，可取",
                ("eq", r"A\left(\frac{\sqrt2}2,\frac{\sqrt2}2\right),\qquad \overrightarrow{PA}=\left(-\frac{\sqrt2}2,\frac{\sqrt2}2\right),\ |\overrightarrow{PA}|=1."),
                r"因为 $D$ 是弦 $BC$ 的中点，所以 $OD\perp BC$ 即 $OD\perp PB$。故 $\angle ODP=90^\circ$，$D$ 在以 $OP$ 为直径的圆上（且位于 $\odot O$ 内或圆上）：",
                ("eq", r"D\left(\frac{\sqrt2}2+\frac{\sqrt2}2\cos\theta,\ \frac{\sqrt2}2\sin\theta\right)."),
                r"则 $\overrightarrow{PD}=\left(\frac{\sqrt2}2(\cos\theta-1),\ \frac{\sqrt2}2\sin\theta\right)$，从而",
                ("eq", r"\overrightarrow{PA}\cdot\overrightarrow{PD}=\frac12\bigl[1-\cos\theta+\sin\theta\bigr]."),
                r"由 $D$ 在 $\odot O$ 内或圆上，需 $\theta$ 对应弧段；但 $1-\cos\theta+\sin\theta=1+\sqrt2\sin(\theta-\frac\pi4)$ 的最大值为 $1+\sqrt2$，在 $\theta=\frac{3\pi}4$ 取得，此时 $D\approx(0.207,0.5)$，$|OD|\approx0.541<1$，确实对应一条与圆相交于 $B,C$ 的割线。故最大值为",
                ("eq", r"\frac{1+\sqrt2}2=\frac12+\frac{\sqrt2}2."),
                r"选 A。",
            ]),
            Method("轨迹方程 + 线性目标：圆上的投影", ["M20", "M02", "M15"], [
                r"同法一，取 $A(\frac{\sqrt2}2,\frac{\sqrt2}2)$。$D(x,y)$ 满足以 $OP$ 为直径的圆：",
                ("eq", r"\left(x-\frac{\sqrt2}2\right)^2+y^2=\frac12\iff x^2+y^2=\sqrt2 x."),
                r"目标",
                ("eq", r"\overrightarrow{PA}\cdot\overrightarrow{PD}=\left(-\frac{\sqrt2}2,\frac{\sqrt2}2\right)\cdot(x-\sqrt2,\ y)=1-\frac{\sqrt2}2(x-y)."),
                r"在圆上，设圆心 $M(\frac{\sqrt2}2,0)$，半径 $\rho=\frac{\sqrt2}2$。令 $u=-x+y$，则 $u$ 在圆心处取 $-M_x=-\frac{\sqrt2}2$，沿方向 $(-1,1)$ 可取到最大值 $-\frac{\sqrt2}2+\rho\sqrt2=-\frac{\sqrt2}2+1$。所以",
                ("eq", r"\max\ \overrightarrow{PA}\cdot\overrightarrow{PD}=1+\frac{\sqrt2}2\left(1-\frac{\sqrt2}2\right)=\frac12+\frac{\sqrt2}2."),
                r"选 A。",
            ]),
        ],
        notes=[
            r"**方法点评**：看到“弦的中点”立刻用垂径定理得 $OD\perp BC$，于是 $D$ 的轨迹是以 $OP$ 为直径的圆（取圆内弧段）；把目标写成该圆上点的线性函数，最大值由圆心到直线距离加半径给出。",
            r"**易错提醒**：$D$ 的轨迹不是整个以 $OP$ 为直径的圆，而是圆在 $\odot O$ 内的一段弧；本题最大值点 $D\approx(0.207,0.5)$ 确实在圆 $O$ 内，因此合法，但取最值后最好核验一次。",
        ],
    ),

    Question(
        id="Q20", year=2023, paper="全国甲卷（文/理）", paper_full="2023年普通高等学校招生全国统一考试数学（全国甲卷·文/理）",
        qno="文12/理10", qtype="单选", score=5, curve="三角", difficulty="较难",
        stem=[
            r"函数 $y=f(x)$ 的图象由函数 $y=\cos\left(2x+\dfrac\pi6\right)$ 的图象向左平移 $\dfrac\pi6$ 个单位长度得到，则 $y=f(x)$ 的图象与直线 $y=\dfrac12x-\dfrac12$ 的交点个数为（　　）",
        ],
        options=[("A", r"$1$"), ("B", r"$2$"), ("C", r"$3$"), ("D", r"$4$")],
        options_twocol=True,
        answer="C", short_answer="C", fig="q20.png",
        fig_caption=r"在同一坐标系中画出 $y=-\sin2x$ 与 $y=\frac{x-1}{2}$ 的图象，观察交点个数",
        blank_cm=3.2, topics="三角函数图象平移；图象交点；导数与单调性",
        methods=[
            Method("平移化简 + 图象法：先定交点存在区间", ["M05", "M01", "M17"], [
                r"图象向左平移 $\dfrac\pi6$：",
                ("eq", r"f(x)=\cos\left[2\left(x+\frac\pi6\right)+\frac\pi6\right]=\cos\left(2x+\frac\pi2\right)=-\sin2x."),
                r"交点满足 $-\sin2x=\dfrac{x-1}2$。因 $|\sin2x|\le1$，右端绝对值也需不大于 $1$：",
                ("eq", r"\left|\frac{x-1}2\right|\le1\Longrightarrow -1\le x\le3."),
                r"在 $[-1,3]$ 上，$y=-\sin2x$ 的周期为 $\pi$，值在 $[-1,1]$ 间振荡，而直线从 $1$ 降到 $-1$。画出两图象（或考察 $g(x)=-\sin2x-\frac{x-1}2$ 的极值点）可知：在 $(0,1)$、$(1,2)$、$(2,3)$ 内各有一次相交，共 $3$ 个交点。",
                r"选 C。",
            ]),
            Method("导数判号：构造 $g(x)$ 并考察极值点符号", ["M05", "M01", "M15"], [
                r"令 $g(x)=-\sin2x-\dfrac{x-1}2$，$x\in[-1,3]$。求导：",
                ("eq", r"g'(x)=-2\cos2x-\frac12."),
                r"令 $g'(x)=0$ 得 $\cos2x=-\dfrac14$。记 $\alpha=\arccos\left(-\dfrac14\right)\approx1.823$，则 $g'$ 在 $[-1,3]$ 上的零点为",
                ("eq", r"x_1=-\frac\alpha2\approx-0.912,\quad x_2=\frac\alpha2\approx0.912,\quad x_3=\pi-\frac\alpha2\approx2.230."),
                r"计算关键点函数值：$g(-1)=\sin2+1>0$，$g(x_1)\approx1.92>0$（极大），$g(x_2)\approx-0.92<0$（极小），$g(x_3)\approx0.35>0$（极大），$g(3)=-\sin6-1<0$。",
                r"于是 $g$ 在 $[-1,x_1]$ 上为正，在 $(x_1,x_2)$ 上由正变负，恰有一次零点；在 $(x_2,x_3)$ 上由负变正，恰有一次零点；在 $(x_3,3]$ 上由正变负，恰有一次零点。共 $3$ 个交点。选 C。",
            ]),
        ],
        notes=[
            r"**方法点评**：平移口诀“左加右减”是对 $x$ 本身加减：向左 $\frac\pi6$ 应把 $x$ 换成 $x+\frac\pi6$，化简后得到 $-\sin2x$。交点个数先由 $|\sin2x|\le1$ 把范围压到 $[-1,3]$，再用图象或导数数零点。",
            r"**易错提醒**：平移时不要写成 $2x+\frac\pi6+\frac\pi6$ 而漏乘 $2$；$2(x+\frac\pi6)+\frac\pi6=2x+\frac\pi2$，结果是 $-\sin2x$。",
        ],
    ),

    Question(
        id="Q21", year=2023, paper="全国甲卷（文）", paper_full="2023年普通高等学校招生全国统一考试数学（全国甲卷·文科）",
        qno="16", qtype="填空", score=5, curve="立体几何", difficulty="中档",
        stem=[
            r"在正方体 $ABCD-A_1B_1C_1D_1$ 中，$AB=4$，$O$ 为 $AC_1$ 的中点。若该正方体的棱与球 $O$ 的球面有公共点，则球 $O$ 的半径的取值范围是 $\underline{\qquad\qquad}$。",
        ],
        answer=r"$[2\sqrt2,\,2\sqrt3]$", short_answer=r"$[2\sqrt2,2\sqrt3]$", fig="q21.png",
        fig_caption=r"$O$ 为正方体中心；图中标出棱上的最近点 $M$ 与一个顶点 $V$，比较中心到它们的距离",
        blank_cm=3.2, topics="正方体；外接球；点到棱的距离；半径范围",
        methods=[
            Method("中心到棱、顶点的距离：夹逼出半径范围", ["M03", "M02", "M01"], [
                r"$AC_1$ 是正方体的体对角线，其中点 $O$ 为正方体中心。以 $O$ 为原点，棱平行于坐标轴，取棱长为 $4$，则顶点坐标为 $(\pm2,\pm2,\pm2)$，每条棱的两个坐标固定为 $\pm2$、一个坐标在 $[-2,2]$ 变化。",
                r"中心 $O$ 到任一条棱的距离为",
                ("eq", r"d_{\text{棱}}=\sqrt{2^2+2^2}=2\sqrt2"),
                r"（棱上的点中到中心最近者）；中心到正方体顶点的距离为",
                ("eq", r"d_{\text{顶点}}=\sqrt{2^2+2^2+2^2}=2\sqrt3"),
                r"（棱上到中心最远者）。球面与棱有公共点，等价于棱上存在点到 $O$ 的距离等于 $r$。棱上的距离连续地取遍 $[2\sqrt2,2\sqrt3]$，故",
                ("eq", r"2\sqrt2\le r\le2\sqrt3."),
            ]),
            Method("坐标验证：任取一条棱求距离范围", ["M02", "M03"], [
                r"由对称性，任取一条棱，例如 $A(2,2,2)$ 到 $B(-2,2,2)$ 的棱，其上的点 $P(t)=(t,2,2)\ (-2\le t\le2)$。则",
                ("eq", r"|OP|=\sqrt{t^2+4+4}=\sqrt{t^2+8}."),
                r"当 $t\in[-2,2]$ 时，$t^2\in[0,4]$，故 $|OP|\in[\sqrt8,\sqrt{12}]=[2\sqrt2,2\sqrt3]$。因此球面与该棱有公共点当且仅当 $r\in[2\sqrt2,2\sqrt3]$；其余棱同理。",
            ]),
        ],
        notes=[
            r"**方法点评**：正方体中心到棱上点的距离，最近点是棱中点、距离为 $\sqrt{2}a/2$（这里 $a=4$），最远点是顶点、距离为 $\frac{\sqrt3}2a$。球面与棱相交即半径落在两者之间。",
            r"**易错提醒**：$O$ 是体对角线 $AC_1$ 的中点，即正方体中心，不是某个顶点或面心；距离区间是闭区间，端点对应相切或过顶点。",
        ],
    ),

    Question(
        id="Q22", year=2023, paper="全国甲卷（理）", paper_full="2023年普通高等学校招生全国统一考试数学（全国甲卷·理科）",
        qno="16", qtype="填空", score=5, curve="三角", difficulty="中档",
        stem=[
            r"在 $\triangle ABC$ 中，$\angle BAC=60^\circ$，$AB=2$，$BC=\sqrt6$，$\angle BAC$ 的角平分线交 $BC$ 于 $D$，则 $AD=$ $\underline{\qquad\qquad}$。",
        ],
        answer=r"$2$", short_answer=r"$2$", fig="q22.png",
        fig_caption=r"$\triangle ABC$ 中 $\angle BAC=60^\circ$，$AB=2$，$BC=\sqrt6$，$AD$ 为 $\angle BAC$ 的角平分线",
        blank_cm=3.0, topics="余弦定理；角平分线；面积法；角平分线长公式",
        methods=[
            Method("余弦定理 + 角平分线长公式", ["M04", "M05", "M16"], [
                r"设 $AC=b$。在 $\triangle ABC$ 中由余弦定理：",
                ("eq", r"BC^2=AB^2+AC^2-2\cdot AB\cdot AC\cos60^\circ,"),
                ("eq", r"6=4+b^2-2b\Longrightarrow b^2-2b-2=0\Longrightarrow b=1+\sqrt3"),
                r"（负根 $1-\sqrt3<0$ 舍去）。",
                r"角平分线 $AD$ 平分 $60^\circ$，故 $\angle BAD=\angle CAD=30^\circ$。由角平分线长公式",
                ("eq", r"AD=\frac{2\cdot AB\cdot AC\cos30^\circ}{AB+AC}=\frac{2\cdot2\cdot(1+\sqrt3)\cdot\frac{\sqrt3}2}{2+(1+\sqrt3)}=\frac{2\sqrt3(1+\sqrt3)}{3+\sqrt3}=2."),
            ]),
            Method("面积法：$S_{\\triangle ABC}=S_{\\triangle ABD}+S_{\\triangle ACD}$", ["M04", "M16"], [
                r"同法一得 $AC=1+\sqrt3$。由面积关系",
                ("eq", r"\frac12\cdot AB\cdot AC\sin60^\circ=\frac12\cdot AB\cdot AD\sin30^\circ+\frac12\cdot AC\cdot AD\sin30^\circ."),
                r"两边乘 $2$，代入 $AB=2$、$\sin60^\circ=\frac{\sqrt3}2$、$\sin30^\circ=\frac12$：",
                ("eq", r"2(1+\sqrt3)\cdot\frac{\sqrt3}2=AD\left(2\cdot\frac12+(1+\sqrt3)\cdot\frac12\right),"),
                ("eq", r"\sqrt3(1+\sqrt3)=AD\cdot\frac{3+\sqrt3}2\Longrightarrow AD=\frac{2(3+\sqrt3)}{3+\sqrt3}=2."),
            ]),
        ],
        notes=[
            r"**方法点评**：已知两边夹角与对边，先用余弦定理求第三边；角平分线长度不必死记公式，用面积分割 $S_{\triangle ABC}=S_{\triangle ABD}+S_{\triangle ACD}$ 两行就能推出。",
            r"**易错提醒**：角平分线两侧角都是 $30^\circ$，面积法中两块三角形的面积分别是 $\frac12 AB\cdot AD\sin30^\circ$ 与 $\frac12 AC\cdot AD\sin30^\circ$，不要漏掉 $AC$ 这一块。",
        ],
    ),

    Question(
        id="Q23", year=2023, paper="新课标Ⅰ卷", paper_full="2023年普通高等学校招生全国统一考试数学（新课标Ⅰ卷）",
        qno="8", qtype="单选", score=5, curve="三角", difficulty="基础",
        stem=[
            r"已知 $\sin(\alpha-\beta)=\dfrac13$，$\cos\alpha\sin\beta=\dfrac16$，则 $\cos(2\alpha+2\beta)=$（　　）",
        ],
        options=[("A", r"$\dfrac79$"), ("B", r"$\dfrac19$"), ("C", r"$-\dfrac19$"), ("D", r"$-\dfrac79$")],
        options_twocol=True,
        answer="B", short_answer=r"$\frac19$", fig="q23.png",
        fig_caption=r"已知两个三角等式，求 $\cos(2\alpha+2\beta)$ 的值",
        blank_cm=3.0, topics="两角和差公式；二倍角公式；整体代换",
        methods=[
            Method("和差角展开 + 整体求 $\\sin(\\alpha+\\beta)$", ["M05", "M16"], [
                r"由",
                ("eq", r"\sin(\alpha-\beta)=\sin\alpha\cos\beta-\cos\alpha\sin\beta=\frac13,\qquad \cos\alpha\sin\beta=\frac16,"),
                r"相加得",
                ("eq", r"\sin\alpha\cos\beta=\frac13+\frac16=\frac12."),
                r"于是",
                ("eq", r"\sin(\alpha+\beta)=\sin\alpha\cos\beta+\cos\alpha\sin\beta=\frac12+\frac16=\frac23."),
                r"由二倍角公式",
                ("eq", r"\cos(2\alpha+2\beta)=1-2\sin^2(\alpha+\beta)=1-2\cdot\frac49=\frac19."),
                r"选 B。",
            ]),
            Method("积化和差/整体换元：把 $\\alpha-\\beta$ 与 $\\alpha+\\beta$ 当两个整体", ["M05", "M16"], [
                r"设 $u=\alpha-\beta$，$v=\alpha+\beta$。已知 $\cos\alpha\sin\beta=\dfrac16$，而",
                ("eq", r"\sin v-\sin u=2\cos\alpha\sin\beta=\frac13."),
                r"又 $\sin u=\dfrac13$，所以 $\sin v=\dfrac13+\dfrac13=\dfrac23$。",
                r"因此 $\cos2v=1-2\sin^2v=1-\dfrac89=\dfrac19$，选 B。",
            ]),
        ],
        notes=[
            r"**方法点评**：条件给出 $\sin(\alpha-\beta)$ 与 $\cos\alpha\sin\beta$，而 $\sin(\alpha+\beta)-\sin(\alpha-\beta)=2\cos\alpha\sin\beta$，两式一拼即得 $\sin(\alpha+\beta)$。",
            r"**易错提醒**：$\cos(2\alpha+2\beta)=\cos2(\alpha+\beta)$，用 $\cos2v=1-2\sin^2v$ 最快；不要误用 $\cos2v=2\cos^2v-1$ 再多求 $\cos v$。",
        ],
    ),

    Question(
        id="Q24", year=2023, paper="新课标Ⅰ卷", paper_full="2023年普通高等学校招生全国统一考试数学（新课标Ⅰ卷）",
        qno="12", qtype="多选", score=5, curve="立体几何", difficulty="较难",
        stem=[
            r"下列物体中，能被整体放入棱长为 $1$（单位：m）的正方体容器（容器壁厚度忽略不计）内的有（　　）",
        ],
        options=[
            ("A", r"直径为 $0.99\text{ m}$ 的球体"),
            ("B", r"所有棱长均为 $1.4\text{ m}$ 的四面体"),
            ("C", r"底面直径为 $0.01\text{ m}$、高为 $1.8\text{ m}$ 的圆柱体"),
            ("D", r"底面直径为 $1.2\text{ m}$、高为 $0.01\text{ m}$ 的圆柱体"),
        ],
        options_twocol=False,
        answer="ABD", short_answer="ABD", fig="q24.png",
        fig_caption=r"单位正方体内接正四面体（棱长 $\sqrt2$）与垂直体对角线截面的正六边形及其内切圆",
        blank_cm=4.2, topics="正方体内接物体；正四面体；截面圆；空间想象",
        methods=[
            Method("构造嵌入 + 最长线段：逐项判定", ["M03", "M02", "M17"], [
                r"**A 项**：球直径 $0.99<1$，沿正方体棱方向放置即可整体放入，A 正确。",
                r"**B 项**：在单位正方体中取四个两两相邻面均不相邻的顶点，例如",
                ("eq", r"(0,0,0),\ (1,1,0),\ (1,0,1),\ (0,1,1),"),
                r"它们构成正四面体，棱长为 $\sqrt{1^2+1^2}=\sqrt2\approx1.414>1.4$。把该正四面体按比例缩小为棱长 $1.4$，仍能放在原正方体内，B 正确。",
                r"**C 项**：圆柱的轴线是一条长为 $1.8$ 的线段，而单位正方体内任意两点间距离不超过体对角线 $\sqrt3\approx1.732<1.8$，故 C 不可能。",
                r"**D 项**：考虑过正方体中心且垂直于体对角线的截面，它是边长 $\dfrac{\sqrt2}2$ 的正六边形，其内切圆半径为",
                ("eq", r"\rho=\frac{\sqrt3}2\cdot\frac{\sqrt2}2=\frac{\sqrt6}4\approx0.6124."),
                r"圆盘半径 $0.6<\rho$；圆柱高 $0.01$，半高 $0.005$ 沿体对角线造成的截面内切圆半径收缩约为 $0.005\sqrt{3/2}\approx0.0061$，此时 $\rho-0.0061\approx0.6063>0.6$，仍可容纳，故 D 正确。选 ABD。",
            ]),
            Method("数值比较法：用直径/高度/截面对角线排除", ["M03", "M15", "M17"], [
                r"A：$0.99<1$，显然可放。",
                r"B：单位正方体可容纳的最大正四面体棱长为 $\sqrt2$，而 $1.4<\sqrt2$，可放。",
                r"C：$1.8>\sqrt3$，超过正方体内部任意线段的最大长度，不能放。",
                r"D：把圆柱的轴垂直于体对角线放置，底面圆落在正六边形截面内；内切圆直径 $2\rho=\frac{\sqrt6}2\approx1.2247>1.2$，考虑高 $0.01$ 造成的半径收缩约 $0.0061$ 后仍有 $\rho-0.0061\approx0.6063>0.6$，可放。选 ABD。",
            ]),
        ],
        notes=[
            r"**方法点评**：判断物体能否放入正方体，常用三把尺子：最长线段是体对角线 $\sqrt3$；最大正四面体棱长 $\sqrt2$；垂直体对角线的正六边形截面内切圆半径 $\frac{\sqrt6}4$。",
            r"**易错提醒**：D 项圆柱直径 $1.2>1$，不能正放，但倾斜 54.7°（轴垂直于体对角线）可以利用正六边形截面放入；要计算截面内切圆而不是正方形内切圆。",
        ],
    ),

    Question(
        id="Q25", year=2023, paper="新课标Ⅱ卷", paper_full="2023年普通高等学校招生全国统一考试数学（新课标Ⅱ卷）",
        qno="8", qtype="单选", score=5, curve="数列", difficulty="中档",
        stem=[
            r"记 $S_n$ 为等比数列 $\{a_n\}$ 的前 $n$ 项和，若 $S_4=-5$，$S_6=21S_2$，则 $S_8=$（　　）",
        ],
        options=[("A", r"$120$"), ("B", r"$85$"), ("C", r"$-85$"), ("D", r"$-120$")],
        options_twocol=True,
        answer="C", short_answer=r"$-85$", fig="q25.png",
        fig_caption=r"等比数列前 $n$ 项和片段 $S_2,S_4,S_6,S_8$ 的示意",
        blank_cm=3.0, topics="等比数列前 n 项和；片段和；公比；整体运算",
        methods=[
            Method("片段和关系：$S_6=S_2+q^2S_4$，$S_8=S_4+q^4S_4$", ["M06", "M07", "M16"], [
                r"设公比为 $q$。若 $S_2=0$，则 $a_1(1+q)=0$，又 $S_4=a_1(1+q)(1+q^2)=0\ne-5$，矛盾，故 $S_2\ne0$。",
                r"由等比数列片段和性质：$S_4=S_2+q^2S_2=S_2(1+q^2)$，$S_6=S_2+q^2S_4=S_2[1+q^2(1+q^2)]$。",
                r"由 $S_6=21S_2$ 得",
                ("eq", r"1+q^2+q^4=21\Longrightarrow q^4+q^2-20=0\Longrightarrow q^2=4"),
                r"（$q^2=-5$ 舍去）。于是 $S_4=S_2(1+q^2)=5S_2=-5$，得 $S_2=-1$；",
                ("eq", r"S_8=S_4+q^4S_4=S_4(1+16)=(-5)\times17=-85."),
                r"选 C。",
            ]),
            Method("求通项/公比：$S_n$ 公式直接算", ["M06", "M07"], [
                r"同法一得 $q^2=4$，即 $q=\pm2$。由 $S_4=\dfrac{a_1(1-q^4)}{1-q}=-5$ 及 $1+q^2=5$ 得 $S_4=S_2(1+q^2)=5S_2\Rightarrow S_2=-1$。",
                r"又 $S_8=S_4+q^4S_4$（后四项是前四项的 $q^4$ 倍），故 $S_8=(-5)(1+16)=-85$。选 C。",
            ]),
        ],
        notes=[
            r"**方法点评**：等比数列的片段和满足 $S_{2n}=S_n+q^nS_n$；本题把 $S_6$ 拆成 $S_2+q^2S_4$，直接得到 $q^2$，再整体求 $S_8$。",
            r"**易错提醒**：不要漏掉 $S_2=0$ 的排除；求出 $q^2=4$ 后不必区分 $q=2$ 还是 $-2$，因为 $S_8$ 只与 $q^4$ 有关。",
        ],
    ),

    Question(
        id="Q26", year=2023, paper="新课标Ⅱ卷", paper_full="2023年普通高等学校招生全国统一考试数学（新课标Ⅱ卷）",
        qno="12", qtype="多选", score=5, curve="概率统计", difficulty="中档",
        stem=[
            r"在信道内传输 $0,1$ 信号，信号的传输相互独立。发送 $0$ 时，收到 $1$ 的概率为 $\alpha\ (0<\alpha<1)$，收到 $0$ 的概率为 $1-\alpha$；发送 $1$ 时，收到 $0$ 的概率为 $\beta\ (0<\beta<1)$，收到 $1$ 的概率为 $1-\beta$。考虑两种传输方案：单次传输和三次传输。单次传输是指每个信号只发送 $1$ 次，三次传输是指每个信号重复发送 $3$ 次。收到的信号需要译码，译码规则如下：单次传输时，收到的信号即为译码；三次传输时，收到的信号中出现次数多的即为译码（例如，若依次收到 $1,0,1$，则译码为 $1$）。则（　　）",
        ],
        options=[
            ("A", r"采用单次传输方案，若依次发送 $1,0,1$，则依次收到 $1,0,1$ 的概率为 $(1-\alpha)(1-\beta)^2$"),
            ("B", r"采用三次传输方案，若发送 $1$，则依次收到 $1,0,1$ 的概率为 $\beta(1-\beta)^2$"),
            ("C", r"采用三次传输方案，若发送 $1$，则译码为 $1$ 的概率为 $\beta(1-\beta)^2+(1-\beta)^3$"),
            ("D", r"当 $0<\alpha<0.5$ 时，若发送 $0$，则采用三次传输方案译码为 $0$ 的概率大于采用单次传输方案译码为 $0$ 的概率"),
        ],
        options_twocol=False,
        answer="ABD", short_answer="ABD", fig="q26.png",
        fig_caption=r"三次发送中收到 $1$ 的个数 $k$ 的组合数；以及发送 $0$ 时单次与三次多数译码成功概率随 $\alpha$ 变化的图象",
        blank_cm=4.3, topics="独立事件；二项分布；多数表决；概率比较",
        methods=[
            Method("逐项计算：独立事件乘法与二项分布", ["M08", "M09", "M15"], [
                r"**A 项**：单次传输发送 $1,0,1$，收到 $1,0,1$ 的概率分别为 $1-\beta$、$1-\alpha$、$1-\beta$，相乘得 $(1-\alpha)(1-\beta)^2$，A 正确。",
                r"**B 项**：三次传输发送 $1$，依次收到 $1,0,1$ 的概率：第一次收到 $1$ 为 $1-\beta$，第二次收到 $0$ 为 $\beta$，第三次收到 $1$ 为 $1-\beta$，故为 $\beta(1-\beta)^2$，B 正确。",
                r"**C 项**：三次传输发送 $1$，译码为 $1$ 即三次中至少两次收到 $1$：",
                ("eq", r"P=\mathrm{C}_{3}^{2}(1-\beta)^2\beta+(1-\beta)^3=3\beta(1-\beta)^2+(1-\beta)^3,"),
                r"C 中少了系数 $3$，错误。",
                r"**D 项**：发送 $0$，单次译码为 $0$ 的概率为 $1-\alpha$；三次译码为 $0$ 的概率（至少两次收到 $0$，每次收到 $0$ 概率 $1-\alpha$，收到 $1$ 概率 $\alpha$）为",
                ("eq", r"P_3=\mathrm{C}_{3}^{2}(1-\alpha)^2\alpha+(1-\alpha)^3=(1-\alpha)^2(1+2\alpha)."),
                r"作差：",
                ("eq", r"P_3-(1-\alpha)=(1-\alpha)\bigl[(1-\alpha)(1+2\alpha)-1\bigr]=(1-\alpha)(\alpha-2\alpha^2)=\alpha(1-\alpha)(1-2\alpha)."),
                r"当 $0<\alpha<\dfrac12$ 时，$\alpha>0$、$1-\alpha>0$、$1-2\alpha>0$，故差为正，D 正确。选 ABD。",
            ]),
            Method("选项反例/结构判断：抓 C 的二项式系数", ["M17", "M08"], [
                r"A、B 都是具体序列的概率，直接按独立事件相乘即可，均正确。",
                r"C 项：三次独立、每次收到 $1$ 的概率为 $1-\beta$，译码为 $1$ 的概率应为 $\mathrm{C}_{3}^{3}(1-\beta)^3+\mathrm{C}_{3}^{2}(1-\beta)^2\beta$，选项给的是 $1$ 倍而非 $3$ 倍，漏掉了“哪一次收到 $0$”的 $3$ 种位置，错误。",
                r"D 项：令 $t=1-\alpha\in(0.5,1)$，三次译码为 $0$ 的概率为 $t^3+3t^2(1-t)=t^2(3-2t)$。作差 $t^2(3-2t)-t=t(t-1)(1-2t)$，由 $t>0$、$t-1<0$、$1-2t<0$ 知差为正，故三次更优，D 正确。选 ABD。",
            ]),
        ],
        notes=[
            r"**方法点评**：三次传输的本质是三次独立重复试验的多数表决，译码概率是二项分布尾概率；比较三次与单次，直接作差因式分解最清楚。",
            r"**易错提醒**：C 项最容易误选，三次中“两次收到 $1$、一次收到 $0$”有 $\mathrm{C}_{3}^{2}=3$ 种位置，不能只写 $\beta(1-\beta)^2$。",
        ],
    ),

    Question(
        id="Q27", year=2023, paper="新课标Ⅱ卷", paper_full="2023年普通高等学校招生全国统一考试数学（新课标Ⅱ卷）",
        qno="16", qtype="填空", score=5, curve="三角", difficulty="中档",
        stem=[
            r"已知函数 $f(x)=\sin(\omega x+\varphi)$，如图，$A,B$ 是直线 $y=\dfrac12$ 与曲线 $y=f(x)$ 的两个交点，若 $|AB|=\dfrac\pi6$，则 $f(\pi)=$ $\underline{\qquad\qquad}$。",
        ],
        answer=r"$-\dfrac{\sqrt3}2$", short_answer=r"$-\frac{\sqrt3}2$", fig="q27.png",
        fig_caption=r"图中 $A,B$ 为直线 $y=\frac12$ 与曲线 $y=f(x)$ 的两个交点，$|AB|=\frac\pi6$；横轴上标出零点 $\frac{2\pi}3$",
        blank_cm=3.2, topics="由图象求三角函数解析式；周期；特殊点",
        methods=[
            Method("相位差求 $\\omega$，零点与符号定 $\\varphi$", ["M05", "M01"], [
                r"设 $A(x_1,\frac12)$，$B(x_2,\frac12)$ 且 $x_2-x_1=\dfrac\pi6$。方程 $\sin t=\dfrac12$ 在同一个正弦“波峰附近”的两解可写为",
                ("eq", r"t_1=\frac\pi6+2k\pi,\qquad t_2=\frac{5\pi}6+2k\pi,"),
                r"相位差 $t_2-t_1=\dfrac{2\pi}3$，故",
                ("eq", r"\omega(x_2-x_1)=\frac{2\pi}3\Longrightarrow \omega\cdot\frac\pi6=\frac{2\pi}3\Longrightarrow \omega=4."),
                r"由图，图象与 $x$ 轴交于点 $x=\dfrac{2\pi}3$，且 $x=0$ 处函数值为负，故",
                ("eq", r"f\left(\frac{2\pi}3\right)=\sin\left(\frac{8\pi}3+\varphi\right)=0\Longrightarrow \frac{8\pi}3+\varphi=k\pi."),
                r"$\varphi=k\pi-\frac{8\pi}3$。此时",
                ("eq", r"f(x)=\sin\left(4x-\frac{8\pi}3+k\pi\right)=\pm\sin\left(4x-\frac{2\pi}3\right)."),
                r"由 $f(0)<0$：$\sin(-\frac{2\pi}3)=-\frac{\sqrt3}2<0$，取正号，即 $f(x)=\sin(4x-\frac{2\pi}3)$。于是",
                ("eq", r"f(\pi)=\sin\left(4\pi-\frac{2\pi}3\right)=\sin\left(-\frac{2\pi}3\right)=-\frac{\sqrt3}2."),
            ]),
            Method("五点法/伸缩比例：先求周期，再代特殊点", ["M05", "M16"], [
                r"把 $y=\sin x$ 的图象横向压缩为原来的 $\frac1\omega$ 倍：原图中 $y=\frac12$ 的两相邻交点横坐标之差为 $\frac{5\pi}6-\frac\pi6=\frac{2\pi}3$，故",
                ("eq", r"\frac{2\pi}{3\omega}=\frac\pi6\Longrightarrow \omega=4."),
                r"由图 $f(\frac{2\pi}3)=0$，且 $f(0)<0$，可取 $f(x)=\sin(4x+\varphi)$ 中 $4\cdot\frac{2\pi}3+\varphi=\pi+2k\pi$，得 $\varphi=2k\pi-\frac{5\pi}3$。取 $\varphi=-\frac{5\pi}3\equiv\frac\pi3\pmod{2\pi}$，则 $f(0)=\sin\frac\pi3>0$ 不符；取加 $\pi$ 的另一支 $\varphi=\frac\pi3-\pi=-\frac{2\pi}3$，则 $f(0)=\sin(-\frac{2\pi}3)<0$，故 $f(x)=\sin(4x-\frac{2\pi}3)$，$f(\pi)=-\frac{\sqrt3}2$。",
            ]),
        ],
        notes=[
            r"**方法点评**：由图象求解析式的顺序是“图象中两点横向距离→ $\omega$；特殊零点→ $\varphi$；再用 $f(0)$ 符号或其他点定支”。本题 $A,B$ 是同一个波峰两侧与 $y=\frac12$ 的交点，相位差为 $\frac{2\pi}3$。",
            r"**易错提醒**：$\sin t=\frac12$ 的两解 $t=\frac\pi6,\frac{5\pi}6$ 之差是 $\frac{2\pi}3$，不是 $\frac\pi3$；求 $\varphi$ 后必须用 $f(0)<0$（或图中趋势）确定符号，否则会多一个相差 $\pi$ 的解。",
        ],
    ),

    Question(
        id="Q39", year=2023, paper="新课标Ⅰ卷", paper_full="2023年普通高等学校招生全国统一考试数学（新课标Ⅰ卷）",
        qno="21", qtype="解答", score=12, curve="概率统计", difficulty="较难",
        stem=[
            r"甲、乙两人投篮，每次由其中一人投篮，规则如下：若命中则此人继续投篮，若未命中则换为对方投篮。无论之前投篮情况如何，甲每次投篮的命中率均为 $0.6$，乙每次投篮的命中率均为 $0.8$。由抽签决定第 $1$ 次投篮的人选，第 $1$ 次投篮的人是甲、乙的概率各为 $0.5$。",
            r"（1）求第 $2$ 次投篮的人是乙的概率；",
            r"（2）求第 $i$ 次投篮的人是甲的概率；",
            r"（3）已知：若随机变量 $X_i$ 服从两点分布，且 $P(X_i=1)=1-P(X_i=0)=q_i\ (i=1,2,\cdots,n)$，则 $E\left(\sum_{i=1}^nX_i\right)=\sum_{i=1}^nq_i$。记前 $n$ 次（即从第 $1$ 次到第 $n$ 次投篮）中甲投篮的次数为 $Y$，求 $E(Y)$。",
        ],
        answer=r"（1）$0.6$；（2）$p_i=\dfrac13+\dfrac16\left(\dfrac25\right)^{i-1}$；（3）$E(Y)=\dfrac n3+\dfrac5{18}\left[1-\left(\dfrac25\right)^n\right]$。",
        short_answer=r"（1）$0.6$；（2）$\frac13+\frac16(\frac25)^{i-1}$；（3）$\frac n3+\frac5{18}[1-(\frac25)^n]$",
        fig="q39.png",
        fig_caption=r"每次投篮后下一名投篮者的转移概率：甲命中 $0.6$ 留甲、未中 $0.4$ 换乙；乙命中 $0.8$ 留乙、未中 $0.2$ 换甲",
        blank_cm=3.4, topics="全概率公式；一阶递推；构造等比数列；期望线性性；示性变量",
        methods=[
            Method("第(1)问｜全概率公式直接分类", ["M08", "M21", "M19"], [
                r"第 $2$ 次是乙有两种互斥情形：第 $1$ 次是甲且甲未命中（换乙），或第 $1$ 次是乙且乙命中（继续乙）。",
                r"由抽签第 $1$ 次是甲、乙各概率 $0.5$，且甲命中率 $0.6$、乙命中率 $0.8$，故",
                ("eq", r"P(\text{第2次乙})=0.5\times(1-0.6)+0.5\times0.8=0.5\times0.4+0.5\times0.8=0.2+0.4=0.6."),
            ]),
            Method("第(2)问｜状态转移递推：构造等比数列求通项", ["M21", "M06", "M19"], [
                r"设 $p_i=P(\text{第 }i\text{ 次是甲})$，则第 $i$ 次是乙的概率为 $1-p_i$，且 $p_1=\dfrac12$。",
                r"第 $i+1$ 次是甲：若第 $i$ 次为甲，需甲命中（概率 $0.6$）；若第 $i$ 次为乙，需乙未命中（概率 $0.2$）。由全概率公式",
                ("eq", r"p_{i+1}=0.6p_i+0.2(1-p_i)=0.4p_i+0.2=\frac25p_i+\frac15."),
                r"求不动点：令 $p=\frac25p+\frac15$ 得 $p=\frac13$。于是",
                ("eq", r"p_{i+1}-\frac13=\frac25\left(p_i-\frac13\right),"),
                r"故 $\left\{p_i-\frac13\right\}$ 是首项 $p_1-\frac13=\frac12-\frac13=\frac16$、公比 $\frac25$ 的等比数列：",
                ("eq", r"p_i=\frac13+\frac16\left(\frac25\right)^{i-1}\qquad(i\in\mathbb N^*)."),
                r"检验 $i=1$：$\frac13+\frac16=\frac12$；$i=2$：$\frac13+\frac16\cdot\frac25=\frac13+\frac1{15}=\frac25$，与第(1)问 $P(\text{第2次乙})=\frac35$ 互补，正确。",
            ]),
            Method("第(3)问｜示性变量 + 期望线性性：直接对 $p_i$ 求和", ["M09", "M07", "M16"], [
                r"令 $X_i=1$ 表示第 $i$ 次由甲投篮，$X_i=0$ 表示第 $i$ 次由乙投篮。则 $X_i$ 服从两点分布，且",
                ("eq", r"P(X_i=1)=p_i=\frac13+\frac16\left(\frac25\right)^{i-1}."),
                r"前 $n$ 次中甲投篮次数 $Y=X_1+X_2+\cdots+X_n$。由期望线性性（题设已给出两点分布情形）：",
                ("eq", r"E(Y)=\sum_{i=1}^np_i=\sum_{i=1}^n\left[\frac13+\frac16\left(\frac25\right)^{i-1}\right]."),
                r"第一项求和为 $\dfrac n3$；第二项是等比数列求和：",
                ("eq", r"\sum_{i=1}^n\left(\frac25\right)^{i-1}=\frac{1-\left(\frac25\right)^n}{1-\frac25}=\frac53\left[1-\left(\frac25\right)^n\right]."),
                r"所以",
                ("eq", r"E(Y)=\frac n3+\frac16\cdot\frac53\left[1-\left(\frac25\right)^n\right]=\frac n3+\frac5{18}\left[1-\left(\frac25\right)^n\right]."),
                r"检验 $n=1$：$E(Y)=p_1=\frac12$，公式给出 $\frac13+\frac5{18}\cdot\frac35=\frac13+\frac16=\frac12$，正确。",
            ]),
        ],
        notes=[
            r"**方法点评**：第(1)问按“第 $1$ 次是谁+是否命中”分类；第(2)问是典型的“两状态马尔可夫链”，设 $p_i$ 后列一阶递推 $p_{i+1}=0.4p_i+0.2$，用不动点 $\frac13$ 构造等比；第(3)问把“次数”拆成 $n$ 个 $0$-$1$ 示性变量，用期望线性性免求 $Y$ 的分布列。",
            r"**一题多问的联系**：$p_2=0.4=p_1$ 对应第(1)问 $P(\text{第2次乙})=0.6$；第(3)问的每项期望正是第(2)问的 $p_i$，所以第(2)问的通项必须写准，否则求和全错。",
            r"**易错提醒**：转移概率不要写反：甲未命中才换乙（$0.4$），乙未命中才换甲（$0.2$），所以 $p_{i+1}=0.6p_i+0.2(1-p_i)$，不是 $0.4p_i+0.8(1-p_i)$。",
        ],
    ),
]
