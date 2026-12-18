# -*- coding: utf-8 -*-
"""Appendix A examples and Appendix B formula sheets for the selected-hard-questions book."""
from .model import Question, Method

EXAMPLES = [
    Question(
        id="A1", year=2026, display_year="补充例题", paper="方法补遗", paper_full="附录 A 方法补遗",
        qno="A1", qtype="解答", score=12, curve="立体几何", difficulty="中档",
        stem=[
            r"已知三棱锥 $P-ABC$ 中，$PA,PB,PC$ 两两垂直，且 $PA=PB=PC=2$，求三棱锥 $P-ABC$ 外接球的表面积。",
        ],
        answer=r"$12\pi$。", short_answer=r"$12\pi$", fig="a1.png",
        fig_caption=r"三条侧棱两两垂直，把三棱锥 $P-ABC$ 补成棱长为 $2$ 的正方体；三棱锥与正方体有相同的外接球",
        blank_cm=4.2, topics="补形法；长方体（正方体）外接球；球的表面积",
        methods=[
            Method("补形法：把三棱锥补成正方体", ["M03", "M02", "M16"], [
                r"因为 $PA,PB,PC$ 两两垂直且长度均为 $2$，可以把三棱锥 $P-ABC$ 看作棱长为 $2$ 的正方体的一角：$P$ 为一个顶点，$A,B,C$ 分别为从 $P$ 出发的三条棱的另一端。",
                r"三棱锥的四个顶点 $P,A,B,C$ 都是正方体的顶点，而正方体的外接球经过它的全部 $8$ 个顶点，所以三棱锥的外接球就是该正方体的外接球。",
                r"正方体体对角线长为 $2\sqrt3$，等于外接球直径 $2R$，故",
                ("eq", r"2R=2\sqrt3\Longrightarrow R=\sqrt3."),
                r"外接球表面积",
                ("eq", r"S=4\pi R^2=4\pi\cdot3=12\pi."),
            ]),
            Method("坐标法：球心在三条互相垂直棱的对称位置", ["M03", "M02"], [
                r"以 $P$ 为原点，$PA,PB,PC$ 分别为 $x,y,z$ 轴，则 $P(0,0,0)$，$A(2,0,0)$，$B(0,2,0)$，$C(0,0,2)$。",
                r"设外接球球心为 $O(x,y,z)$，由 $OP=OA=OB=OC$：",
                ("eq", r"x^2+y^2+z^2=(x-2)^2+y^2+z^2\Longrightarrow x=1,"),
                r"同理 $y=z=1$。故球心 $O(1,1,1)$，半径",
                ("eq", r"R=OP=\sqrt{1^2+1^2+1^2}=\sqrt3,\qquad S=4\pi R^2=12\pi."),
            ]),
        ],
        notes=[
            r"**方法点评**：三条棱两两垂直的三棱锥是“补形法”的标准模型——补成长方体后，外接球直径就是长方体的体对角线 $\sqrt{PA^2+PB^2+PC^2}$。",
            r"**易错提醒**：外接球直径是正方体对角线 $2\sqrt3$，不是棱长 $2$；表面积公式是 $4\pi R^2$，不要算成体积 $\frac43\pi R^3$。",
        ],
    ),

    Question(
        id="A2", year=2026, display_year="补充例题", paper="方法补遗", paper_full="附录 A 方法补遗",
        qno="A2", qtype="解答", score=12, curve="数列", difficulty="中档",
        stem=[
            r"已知数列 $\{a_n\}$ 满足 $a_1=1$，$a_{n+1}=2a_n+1$。",
            r"（1）求 $\{a_n\}$ 的通项公式；",
            r"（2）求 $\{a_n\}$ 的前 $n$ 项和 $S_n$。",
        ],
        answer=r"（1）$a_n=2^n-1$；（2）$S_n=2^{n+1}-2-n$。",
        short_answer=r"（1）$a_n=2^n-1$；（2）$S_n=2^{n+1}-2-n$", fig="a2.png",
        fig_caption=r"由 $a_{n+1}+1=2(a_n+1)$ 知 $\{a_n+1\}$ 是首项 $2$、公比 $2$ 的等比数列，故 $a_n=2^n-1$；求和拆成等比数列 $2^n$ 与常数 $-1$",
        blank_cm=4.2, topics="一阶线性递推；构造等比数列；分组求和",
        methods=[
            Method("构造等比：$a_{n+1}+1=2(a_n+1)$", ["M06", "M16", "M07"], [
                r"把递推式两边同加 $1$：",
                ("eq", r"a_{n+1}+1=2a_n+2=2(a_n+1)."),
                r"所以 $\{a_n+1\}$ 是首项 $a_1+1=2$、公比 $2$ 的等比数列：",
                ("eq", r"a_n+1=2\cdot2^{n-1}=2^n\Longrightarrow a_n=2^n-1."),
                r"分组求和：",
                ("eq", r"S_n=\sum_{k=1}^n(2^k-1)=\frac{2(1-2^n)}{1-2}-n=2^{n+1}-2-n."),
            ]),
            Method("迭代法 + 错位相减", ["M06", "M07"], [
                r"由递推式迭代：",
                ("eq", r"a_n=2a_{n-1}+1=2^2a_{n-2}+2+1=\cdots=2^{n-1}a_1+(2^{n-2}+\cdots+2+1)."),
                r"因 $a_1=1$，故",
                ("eq", r"a_n=2^{n-1}+(2^{n-1}-1)=2^n-1."),
                r"求和：$S_n=(2^1+\cdots+2^n)-n$，其中等比数列和为 $2^{n+1}-2$，故 $S_n=2^{n+1}-2-n$。",
            ]),
        ],
        notes=[
            r"**方法点评**：形如 $a_{n+1}=pa_n+q\ (p\ne1)$ 的一阶线性递推，标准做法是找不动点 $x=px+q$，再构造 $a_{n+1}-x=p(a_n-x)$；本题不动点为 $-1$，故构造 $a_{n+1}+1$。",
            r"**易错提醒**：首项 $a_1+1=2$，所以 $a_n+1=2\cdot2^{n-1}=2^n$，不要漏乘首项；$S_n$ 是 $n$ 个 $2^k$ 之和再减 $n$。",
        ],
    ),

    Question(
        id="A3", year=2026, display_year="补充例题", paper="方法补遗", paper_full="附录 A 方法补遗",
        qno="A3", qtype="解答", score=12, curve="概率统计", difficulty="中档",
        stem=[
            r"某射手每次射击命中的概率为 $0.6$，各次射击相互独立，共射击 $5$ 次。记命中次数为 $X$。",
            r"（1）求 $X$ 的分布列、数学期望与方差；",
            r"（2）求 $X$ 的最可能取值（概率最大时的命中次数）。",
        ],
        answer=r"（1）$P(X=k)=\mathrm{C}_{5}^{k}0.6^k0.4^{5-k}$，$E(X)=3$，$D(X)=\dfrac65$；（2）$X=3$。",
        short_answer=r"（1）见解析，$E(X)=3,D(X)=\frac65$；（2）$3$", fig="a3.png",
        fig_caption=r"$X\sim B(5,0.6)$；分布列概率在 $k=3$ 处最大，$E(X)=np=3$，$D(X)=np(1-p)=\frac65$",
        blank_cm=4.2, topics="二项分布；分布列；期望方差；最可能次数",
        methods=[
            Method("二项分布公式：分布列、期望、方差", ["M08", "M09", "M11"], [
                r"每次射击只有命中/未命中两种结果且相互独立，故 $X\sim B(5,0.6)$：",
                ("eq", r"P(X=k)=\mathrm{C}_{5}^{k}0.6^k0.4^{5-k},\qquad k=0,1,2,3,4,5."),
                r"具体分布列：",
                ("eq", r"\begin{array}{c|cccccc} k&0&1&2&3&4&5\\ \hline P&\frac{32}{3125}&\frac{240}{3125}&\frac{720}{3125}&\frac{1080}{3125}&\frac{810}{3125}&\frac{243}{3125}\end{array}"),
                r"期望与方差：",
                ("eq", r"E(X)=np=5\times0.6=3,\qquad D(X)=np(1-p)=5\times0.6\times0.4=\frac65."),
            ]),
            Method("概率比法求最可能次数：比较 $P(X=k+1)$ 与 $P(X=k)$", ["M09", "M15", "M19"], [
                r"对 $k=0,1,2,3,4$，",
                ("eq", r"\frac{P(X=k+1)}{P(X=k)}=\frac{\mathrm{C}_{5}^{k+1}}{\mathrm{C}_{5}^{k}}\cdot\frac{0.6}{0.4}=\frac{5-k}{k+1}\cdot\frac32."),
                r"当 $\dfrac{5-k}{k+1}\cdot\dfrac32>1$ 时概率递增：解 $3(5-k)>2(k+1)\Rightarrow15-3k>2k+2\Rightarrow k<2.6$；故 $k=0,1,2$ 时递增（$P_0<P_1<P_2<P_3$）。当 $k=3$ 时比值 $<1$，此后递减。",
                r"故 $k=3$ 时概率最大，最可能命中 $3$ 次。",
            ]),
        ],
        notes=[
            r"**方法点评**：$n$ 次独立重复试验的命中次数服从二项分布；最可能次数可由相邻概率之比与 $1$ 比较得到，一般落在 $(n+1)p$ 附近。",
            r"**易错提醒**：本题 $(n+1)p=3.6$，最可能次数是 $3$ 而不是 $4$，需通过比较 $P(X=3)$ 与 $P(X=4)$ 确认。",
        ],
    ),

    Question(
        id="A4", year=2026, display_year="补充例题", paper="方法补遗", paper_full="附录 A 方法补遗",
        qno="A4", qtype="解答", score=12, curve="新定义", difficulty="中档",
        stem=[
            r"从集合 $\{1,2,\cdots,10\}$ 中任取 $4$ 个不同的数，若这 $4$ 个数经过适当排列可以构成等差数列，则称这 $4$ 个数构成一个“好数组”。求“好数组”的个数。",
        ],
        answer=r"$12$ 个。", short_answer=r"$12$", fig="a4.png",
        fig_caption=r"四项等差数列 $\{a,a+d,a+2d,a+3d\}$ 在 $1\sim10$ 内：$d=1$ 有 $7$ 组，$d=2$ 有 $4$ 组，$d=3$ 有 $1$ 组，共 $12$ 组",
        blank_cm=4.2, topics="等差数列；新定义；分类计数；集合",
        methods=[
            Method("按公差 $d$ 分类：最小项 $a$ 的范围决定个数", ["M14", "M10", "M19"], [
                r"好数组的 $4$ 个数必可写成 $\{a,a+d,a+2d,a+3d\}$，其中 $a,d$ 为正整数且 $a+3d\le10$。固定 $d$，$a$ 可取 $1,2,\cdots,10-3d$，故有 $10-3d$ 个。",
                r"由 $a+3d\le10$ 得 $d\le3$：",
                ("bullet", r"$d=1$：$a=1,\cdots,7$，共 $7$ 个；"),
                ("bullet", r"$d=2$：$a=1,\cdots,4$，共 $4$ 个；"),
                ("bullet", r"$d=3$：$a=1$，共 $1$ 个。"),
                r"合计",
                ("eq", r"7+4+1=12."),
            ]),
            Method("按首尾两项（或中间和）分类：避免重复计数", ["M14", "M10", "M16"], [
                r"一个四项等差数列由首项 $a$ 与末项 $b=a+3d$ 决定，且 $b-a$ 必须是 $3$ 的倍数。只需数 $1\le a<b\le10$、$b\equiv a\pmod3$ 的对数。",
                r"按模 $3$ 的余数分类：$\{1,4,7,10\}$ 有 $4$ 个数，任取首尾一对唯一确定一个公差为 $(b-a)/3$ 的等差数列，共有 $\mathrm{C}_{4}^{2}=6$ 个；$\{2,5,8\}$ 有 $3$ 个，$\mathrm{C}_{3}^{2}=3$ 个；$\{3,6,9\}$ 有 $3$ 个，$\mathrm{C}_{3}^{2}=3$ 个。",
                r"合计",
                ("eq", r"\mathrm{C}_{4}^{2}+\mathrm{C}_{3}^{2}+\mathrm{C}_{3}^{2}=6+3+3=12."),
            ]),
        ],
        notes=[
            r"**方法点评**：新定义“好数组”本质是四项等差数列的无序集合；按公差 $d$ 分类最直接，也可以转化为“首尾差是 $3$ 的倍数”再按模 $3$ 余数组合计数。",
            r"**易错提醒**：$\{a,a+d,a+2d,a+3d\}$ 中 $d$ 可为分数吗？由于元素都是整数，最小差 $d$ 一定是正整数（不能把如 $1,2.5,4,5.5$ 放进来），所以只需 $d=1,2,3$。",
        ],
    ),
]

FORMULA_SECTIONS = [
    ("一、三角与解三角形", [
        ("和差角公式", r"$\sin(\alpha\pm\beta)=\sin\alpha\cos\beta\pm\cos\alpha\sin\beta$", r"$\cos(\alpha\pm\beta)=\cos\alpha\cos\beta\mp\sin\alpha\sin\beta$。"),
        ("二倍角公式", r"$\sin2\alpha=2\sin\alpha\cos\alpha,\ \cos2\alpha=1-2\sin^2\alpha=2\cos^2\alpha-1$", r"由 $\cos2\alpha$ 的三种形式按已知量选用。"),
        ("正弦定理", r"$\dfrac a{\sin A}=\dfrac b{\sin B}=\dfrac c{\sin C}=2R$", r"边化角：$a=2R\sin A$；角化边：$\sin A=\frac a{2R}$。"),
        ("余弦定理", r"$a^2=b^2+c^2-2bc\cos A$", r"变形 $\cos A=\frac{b^2+c^2-a^2}{2bc}$；已知两边夹角求第三边。"),
        ("面积与角平分线", r"$S=\frac12ab\sin C$；$AD=\dfrac{2bc\cos\frac A2}{b+c}$", r"角平分线长也可由 $S_{\triangle ABC}=S_{\triangle ABD}+S_{\triangle ACD}$ 推得。"),
        ("三角函数图象平移", r"$y=\sin(\omega x+\varphi)$ 左移 $a$：$y=\sin[\omega(x+a)+\varphi]$", r"“左加右减”只对 $x$ 加减，必须括号整体替换。"),
    ]),
    ("二、数列与递推", [
        ("等差数列", r"$a_n=a_1+(n-1)d,\quad S_n=\frac{n(a_1+a_n)}2$", r"四项 $a,a+d,a+2d,a+3d$ 成等差。"),
        ("等比数列", r"$a_n=a_1q^{n-1},\quad S_n=\frac{a_1(1-q^n)}{1-q}\ (q\ne1)$", r"片段和：$S_{2n}=S_n+q^nS_n$。"),
        ("一阶线性递推", r"$a_{n+1}-x=p(a_n-x)$，$x=\dfrac{q}{1-p}$", r"由 $a_{n+1}=pa_n+q$ 构造等比数列 $a_n-x$；$p=1$ 时用累加法。"),
        ("差分/周期", r"$a_{n+1}=a_n+f(n)$ 用累加；$a_{n+1}=f(n)a_n$ 用累乘", r"由递推式写出前若干项，若出现重复即得周期。"),
        ("错位相减与裂项", r"$\sum k r^{k-1}$ 用错位相减；$\frac1{n(n+1)}=\frac1n-\frac1{n+1}$", r"等差×等比型用错位相减，分式型优先裂项。"),
    ]),
    ("三、概率统计", [
        ("独立事件", r"$P(AB)=P(A)P(B)$；对立事件 $P(\bar A)=1-P(A)$", r"“至少一次”优先用对立事件。"),
        ("二项分布", r"$X\sim B(n,p)$：$P(X=k)=\mathrm{C}_{ }^{n}kp^k(1-p)^{n-k}$", r"$E(X)=np,\ D(X)=np(1-p)$。"),
        ("期望线性性", r"$E(X+Y)=E(X)+E(Y)$；$E(aX+b)=aE(X)+b$", r"示性变量法：$X=\sum I_i\Rightarrow E(X)=\sum P(I_i=1)$。"),
        ("古典概型计数", r"$P(A)=\dfrac{\text{有利基本事件数}}{\text{总基本事件数}}$", r"有序/无序要统一；无放回抽取总数为排列或组合。"),
        ("条件概率与全概率", r"$P(B\mid A)=\dfrac{P(AB)}{P(A)}$；$P(B)=\sum P(A_i)P(B\mid A_i)$", r"多阶段、多状态问题画树状图或用全概率公式。"),
    ]),
    ("四、立体几何与球", [
        ("球的体积与表面积", r"$V=\frac43\pi R^3,\quad S=4\pi R^2$", r"已知体积先反求 $R$；记得开立方。"),
        ("球的截面", r"球心到截面距离 $d$：$r^2+d^2=R^2$", r"截面圆半径 $r$；球心在截面圆心的法线上。"),
        ("长方体/正方体外接球", r"$2R=\sqrt{a^2+b^2+c^2}$", r"三棱锥三条侧棱两两垂直时补成长方体。"),
        ("正方体中的三个极值", r"最长线段 $\sqrt3$；最大正四面体棱长 $\sqrt2$；正六边形截面内切圆半径 $\frac{\sqrt6}{4}$", r"垂直体对角线的截面为正六边形。"),
        ("圆柱内切等球", r"球心区域：半径 $R-r$、高 $H-2r$ 的小圆柱", r"两球相切时球心距 $2r$，常作轴截面化为矩形内两圆。"),
    ]),
    ("五、解析几何与常用不等式", [
        ("圆与弦长", r"$d=\frac{|Ax_0+By_0+C|}{\sqrt{A^2+B^2}}$；弦长 $=2\sqrt{r^2-d^2}$", r"过圆内定点的最短弦垂直于圆心与定点的连线。"),
        ("对称换元", r"$s=x+y,\ p=xy$：$x^2+y^2=s^2-2p$，$x^2+y^2-xy=s^2-3p$", r"实数条件：$s^2\ge4p$（判别式非负）。"),
        ("基本不等式", r"$a^2+b^2\ge2ab,\quad \frac{a+b}2\ge\sqrt{ab}\ (a,b>0)$", r"注意“一正二定三相等”，等号条件要写出。"),
        ("三项均值/柯西", r"$\frac{a+b+c}3\ge\sqrt[3]{abc}$；$(a^2+b^2)(c^2+d^2)\ge(ac+bd)^2$", r"求 $x^2(8-x^2)$ 最大值可用 $ab\le(\frac{a+b}2)^2$。"),
        ("对数凹凸性", r"$\ln\frac{u+v}2>\frac{\ln u+\ln v}2>\sqrt{\ln u\ln v}$（$u,v>1,\ u\ne v$）", r"用于比较 $\ln10^2$ 与 $\ln9\ln11$ 等对数乘积。"),
    ]),
]
