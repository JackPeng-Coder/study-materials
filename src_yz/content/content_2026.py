# -*- coding: utf-8 -*-
"""2026 年全国卷选填压轴题（5 题）。"""
from .model import Question, Method

QUESTIONS = [
    Question(
        id="Q01", year=2026, paper="全国一卷", paper_full="2026年普通高等学校招生全国统一考试数学（全国一卷）",
        qno="8", qtype="单选", score=5, curve="概率统计", difficulty="中档",
        stem=[
            r"设 $U=\{(x_1,x_2,x_3)\mid x_i\in\{-2,-1,1,2\},\ i=1,2,3\}$ 为空间中 $64$ 个点构成的集合，点 $P(1,1,1)$。记样本空间 $\Omega=\complement_U\{P\}$，从 $\Omega$ 中随机取一个点。对 $\Omega$ 中的每个点 $A(x_1,x_2,x_3)$，令 $X(A)=x_1+x_2+x_3$，则 $X$ 的数学期望值为（　　）",
        ],
        options=[("A", r"$-\dfrac1{21}$"), ("B", r"$-\dfrac1{63}$"), ("C", r"$0$"), ("D", r"$\dfrac17$")],
        answer="A", short_answer=r"$-\frac1{21}$", fig="q01.png",
        fig_caption=r"全集 $U$ 的 $64$ 个点与去掉的点 $P(1,1,1)$；$X(A)=x_1+x_2+x_3$",
        blank_cm=3.2, topics="样本空间；期望；对称性；补集思想",
        methods=[
            Method("整体求和：先算全集 $U$ 上 $X$ 的总和，再减去 $P$", ["M09", "M16", "M01"], [
                r"在全集 $U$ 中，每个坐标 $x_i$ 都独立地取 $-2,-1,1,2$，其和为 $0$。因此固定另外两个坐标，对 $x_i$ 求和时正负抵消。",
                ("eq", r"\sum_{A\in U}X(A)=\sum_{A\in U}(x_1+x_2+x_3)=0."),
                r"去掉点 $P(1,1,1)$ 后，$X(P)=1+1+1=3$，所以",
                ("eq", r"\sum_{A\in\Omega}X(A)=0-3=-3."),
                r"$\Omega$ 中恰有 $63$ 个等可能的点，故",
                ("eq", r"E(X)=\frac{-3}{63}=-\frac1{21}."),
                r"选 A。",
            ]),
            Method("期望线性性 + 条件修正：每个坐标在 $U$ 上均值为 $0$", ["M09", "M16"], [
                r"若在 $U$ 中均匀取点，则每个坐标 $x_i$ 的分布关于 $0$ 对称，$E_U(x_i)=0$，从而 $E_U(X)=0$。",
                r"现在改为在 $\Omega=U\setminus\{P\}$ 上均匀取点，相当于把 $64$ 个点中 $X=3$ 的一个点去掉，故",
                ("eq", r"E_\Omega(X)=\frac{64E_U(X)-X(P)}{63}=\frac{0-3}{63}=-\frac1{21}."),
                r"选 A。",
            ]),
            Method("对称配对：每个点与它的相反点配对", ["M16", "M17"], [
                r"$U$ 的坐标只取 $\pm1,\pm2$，故 $U$ 中的 $64$ 个点可全部按 $A$ 与 $-A$ 配成 $32$ 对；每对中 $A$ 与 $-A$ 的 $X$ 值互为相反数，对总和贡献为 $0$，故全集总和为 $0$。",
                r"去掉 $P$ 后总和为 $-3$，共 $63$ 个点，所以 $E(X)=-3/63=-1/21$。选 A。",
            ]),
        ],
        notes=[
            r"**方法点评**：本题是“补集 + 对称”求期望的典型：全集上每个坐标正负均匀抵消，总和为 $0$，去掉一个特殊点后只需修正一次。",
            r"**易错提醒**：$\Omega$ 有 $63$ 个点而不是 $64$ 个；$P(1,1,1)$ 的 $X$ 值是 $3$，不是 $1$。",
        ],
    ),

    Question(
        id="Q02", year=2026, paper="全国一卷", paper_full="2026年普通高等学校招生全国统一考试数学（全国一卷）",
        qno="11", qtype="多选", score=6, curve="解析几何", difficulty="较难",
        stem=[
            r"已知圆 $C_1:(x+1)^2+y^2=1$，$C_2:(x-1)^2+y^2=1$，$C_3:x^2+(y-\sqrt3)^2=1$，直线 $l:y=kx+b$ 与 $C_1,C_2,C_3$ 均有两个交点。记 $l$ 被 $C_1,C_2,C_3$ 截得的弦长分别为 $s_1,s_2,s_3$，则（　　）",
        ],
        options=[
            ("A", r"$k$ 可以取任意实数"),
            ("B", r"满足 $s_1=s_2=s_3$ 的直线 $l$ 共有 $3$ 条"),
            ("C", r"满足 $s_1+s_2+s_3=3$ 的直线 $l$ 多于 $3$ 条"),
            ("D", r"当 $b=0$ 时，$s_1+s_2+s_3$ 的最大值为 $\dfrac{2\sqrt{21}}3$"),
        ],
        options_twocol=False,
        answer="BCD", short_answer="BCD", fig="q02.png",
        fig_caption=r"三个单位圆圆心构成边长 $2$ 的正三角形；直线到三个圆心的距离 $d_i<1$，弦长 $s_i=2\sqrt{1-d_i^2}$",
        blank_cm=4.2, topics="圆与直线；弦长公式；点到直线距离；最值",
        methods=[
            Method("弦长公式 + 距离条件：把选项翻译成 $d_1,d_2,d_3$ 的关系", ["M20", "M02", "M15", "M17"], [
                r"圆心分别为 $C_1(-1,0)$、$C_2(1,0)$、$C_3(0,\sqrt3)$，半径均为 $1$。设 $C_i$ 到 $l:kx-y+b=0$ 的距离为 $d_i$，则",
                ("eq", r"d_1=\frac{|b-k|}{\sqrt{1+k^2}},\quad d_2=\frac{|b+k|}{\sqrt{1+k^2}},\quad d_3=\frac{|b-\sqrt3|}{\sqrt{1+k^2}}."),
                r"直线与三个圆均有两个交点等价于 $d_1,d_2,d_3<1$，且弦长",
                ("eq", r"s_i=2\sqrt{1-d_i^2}."),
                r"**A 项**：$d_1<1$ 与 $d_2<1$ 要求 $b$ 同时满足 $|b-k|<r$ 与 $|b+k|<r$，其中 $r=\sqrt{1+k^2}$，即",
                ("eq", r"k-r<b<r-k\quad(k>0)."),
                r"再由 $d_3<1$ 得 $\sqrt3-r<b<\sqrt3+r$。两区间有公共点需 $r-k>\sqrt3-r$，即 $2\sqrt{1+k^2}>k+\sqrt3$；平方整理得",
                ("eq", r"(\sqrt3 k-1)^2>0,"),
                r"故 $k\ne\dfrac1{\sqrt3}$（$k<0$ 时对称得 $k\ne-\dfrac1{\sqrt3}$）。所以 $k$ 不能取任意实数，A 错误。",
                r"**B 项**：$s_1=s_2=s_3\iff d_1=d_2=d_3$。三圆心构成边长 $2$ 的正三角形，到三顶点等距的直线必平行于某一边且位于该边与对顶点正中间，共 $3$ 条；此时 $d_i=\dfrac{\sqrt3}{2}<1$，确实与三个圆均相交，B 正确。",
                r"**D 项**（先看 $b=0$）：此时 $d_1=d_2=\dfrac{|k|}{\sqrt{1+k^2}}$，$d_3=\dfrac{\sqrt3}{\sqrt{1+k^2}}$。由 $d_3<1$ 得 $k^2>2$，令 $t=\sqrt{k^2-2}>0$，则",
                ("eq", r"s_1+s_2+s_3=\frac4{\sqrt{1+k^2}}+\frac{2\sqrt{k^2-2}}{\sqrt{1+k^2}}=\frac{4+2t}{\sqrt{t^2+3}}."),
                r"设 $f(t)=\dfrac{2(t+2)}{\sqrt{t^2+3}}$，则 $f'(t)=\dfrac{2(3-2t)}{(t^2+3)^{3/2}}$，故 $t=\dfrac32$ 时取最大值",
                ("eq", r"f\left(\frac32\right)=\frac{2\cdot\frac72}{\sqrt{\frac{21}{4}}}=\frac{14}{\sqrt{21}}=\frac{2\sqrt{21}}3."),
                r"D 正确。",
                r"**C 项**：在 $b=0$ 的情形，$s_1+s_2+s_3=3$ 等价于 $f(t)=3$，即",
                ("eq", r"2(t+2)=3\sqrt{t^2+3}\Longrightarrow 5t^2-16t+11=0\Longrightarrow t=1\ \text{或}\ t=\frac{11}{5}."),
                r"于是 $k^2=t^2+2=3$ 或 $k^2=\dfrac{171}{25}$，得 $k=\pm\sqrt3$ 或 $k=\pm\dfrac{\sqrt{171}}5$，已得到 $4$ 条直线，且均满足 $d_i<1$，故多于 $3$ 条，C 正确。",
                r"综上选 BCD。",
            ]),
            Method("等边三角形模型：先看对称直线，再用函数与方程", ["M20", "M15", "M17"], [
                r"三圆心构成等边三角形，边长 $2$，高 $\sqrt3$。直线与三圆相交的临界由 $d_i=1$ 给出。",
                r"**B 项**：$s_1=s_2=s_3\iff$ 直线到三顶点距离相等，即平行于一边且过三角形中位线，共 $3$ 条；到顶点距离为高的一半 $\sqrt3/2<1$，符合。",
                r"**D、C 项**：取 $b=0$（直线过 $C_1C_2$ 中点即原点），由对称性 $s_1=s_2$，设 $t=\sqrt{k^2-2}>0$，得 $s_1+s_2+s_3=\dfrac{4+2t}{\sqrt{t^2+3}}$。求导得 $t=\frac32$ 时最大 $2\sqrt{21}/3$，D 正确；令其等于 $3$ 得 $t=1$ 或 $\frac{11}{5}$，对应 $4$ 条直线，C 正确。",
                r"**A 项**：当 $k=\frac1{\sqrt3}$ 时，$l$ 到 $C_2,C_3$ 的距离不能同时小于 $1$（几何上此时 $C_2,C_3$ 的公切线位置冲突），故不是任意实数。选 BCD。",
            ]),
        ],
        notes=[
            r"**方法点评**：三个等圆问题优先把弦长转化为圆心到直线的距离；$s_i=2\sqrt{1-d_i^2}$ 单调递减，所以比较弦长就是比较距离。C、D 两项都可在 $b=0$ 的对称族中用同一个函数 $f(t)=\frac{2(t+2)}{\sqrt{t^2+3}}$ 解决。",
            r"**易错提醒**：A 项不是“$k$ 任意”，$k=\pm\frac1{\sqrt3}$ 时三个距离条件不能同时严格小于 $1$；B 项要确认三条等距直线确实与圆相交（$d=\frac{\sqrt3}2<1$）。",
        ],
    ),

    Question(
        id="Q03", year=2026, paper="全国一卷", paper_full="2026年普通高等学校招生全国统一考试数学（全国一卷）",
        qno="14", qtype="填空", score=5, curve="数列", difficulty="较难",
        stem=[
            r"设实数 $q$ 满足：存在数列 $\{a_n\}$，使得对任意 $n\in\mathbb N^*$，均有 $a_1+a_2+\cdots+a_{3n}=n^2+n$，且 $\{a_n\}$ 中有某连续 $9$ 项 $a_k,a_{k+1},\cdots,a_{k+8}$ 是公比为 $q$ 的等比数列。则 $q$ 的最大值为 $\underline{\qquad\qquad}$。",
        ],
        answer=r"$\dfrac{\sqrt[3]{12}}2$", short_answer=r"$\frac{\sqrt[3]{12}}2$", fig="q03.png",
        fig_caption=r"每连续三项为一块 $B_n$，其和为 $2n$；按等比数列起点 $k\bmod3$ 分三类，完整块之和成等比，公比为 $q^3$",
        blank_cm=3.4, topics="数列前 n 项和；分块求和；等比数列；分类讨论；最值",
        methods=[
            Method("分块求和 + 起点模 $3$ 分类：把 $q^3$ 卡到 $\frac32$", ["M06", "M07", "M19", "M15"], [
                r"记 $S_{3n}=n^2+n$。把每连续 $3$ 项作为一块：",
                ("eq", r"T_n=a_{3n-2}+a_{3n-1}+a_{3n}=S_{3n}-S_{3n-3}=n^2+n-\bigl[(n-1)^2+(n-1)\bigr]=2n."),
                r"设从 $a_k$ 开始的连续 $9$ 项为 $x,xq,\cdots,xq^8$，记 $C=1+q+q^2$。完整包含在这 $9$ 项中的三项块必为完整块，且从左到右块和之比为 $q^3$。按 $k$ 除以 $3$ 的余数分类：",
                r"**① $k=3m+1$**：$9$ 项恰好是三个完整块 $B_{m+1},B_{m+2},B_{m+3}$，故",
                ("eq", r"xC=2(m+1),\quad xq^3C=2(m+2),\quad xq^6C=2(m+3)."),
                r"由前两式 $q^3=\dfrac{m+2}{m+1}$，由后两式 $q^3=\dfrac{m+3}{m+2}$，二者不等，矛盾。此情形不可能。",
                r"**② $k=3m+2\ (m\ge0)$**：$9$ 项中完整块为 $B_{m+2},B_{m+3}$，分别对应 $xq^2,xq^3,xq^4$ 与 $xq^5,xq^6,xq^7$，故",
                ("eq", r"xq^2C=2(m+2),\qquad xq^5C=2(m+3)\Longrightarrow q^3=\frac{m+3}{m+2}\le\frac32."),
                r"**③ $k=3m\ (m\ge1)$**：完整块为 $B_{m+1},B_{m+2}$，分别对应 $xq,xq^2,xq^3$ 与 $xq^4,xq^5,xq^6$，故",
                ("eq", r"xqC=2(m+1),\qquad xq^4C=2(m+2)\Longrightarrow q^3=\frac{m+2}{m+1}\le\frac32."),
                r"三种情形中只有②③可能，且均有 $q^3\le\dfrac32$，故 $q\le\sqrt[3]{\dfrac32}=\dfrac{\sqrt[3]{12}}2$。",
            ]),
            Method("构造取等：验证 $q=\\sqrt[3]{3/2}$ 确实能取到", ["M14", "M18", "M07"], [
                r"上界已经证明。下面说明 $q^3=\dfrac32$ 可以达到。取 $k=2$（情形②中 $m=0$），令 $q^3=\dfrac32$，记 $C=1+q+q^2$，取 $x=\dfrac{4}{q^2C}$，并令",
                ("eq", r"a_2=x,\quad a_3=xq,\quad a_4=xq^2,\quad a_5=xq^3=\frac32x,\quad a_6=xq^4,\quad a_7=xq^5,\quad a_8=xq^6,\quad a_9=xq^7,\quad a_{10}=xq^8."),
                r"则 $a_2,\cdots,a_{10}$ 是公比为 $q$ 的等比数列，且第二块与第三块之和分别为",
                ("eq", r"a_4+a_5+a_6=xq^2C=4,\qquad a_7+a_8+a_9=xq^5C=q^3\cdot4=6."),
                r"再取 $a_1=2-a_2-a_3=2-x(1+q)$，使 $a_1+a_2+a_3=2$；取 $a_{11}=0$，$a_{12}=8-a_{10}=8-xq^8$，使 $a_{10}+a_{11}+a_{12}=8$。从第 $13$ 项起，把数列按每三项一组任意取值，使第 $n$ 组和为 $2n$（$n\ge5$）。",
                r"于是对一切 $n$，$a_1+\cdots+a_{3n}=2+4+\cdots+2n=n^2+n$，且满足题设的连续 $9$ 项等比数列存在。故最大值确为 $\dfrac{\sqrt[3]{12}}2$。",
            ]),
        ],
        notes=[
            r"**方法点评**：$S_{3n}=n^2+n$ 的第一反应是“相邻作差得每三项之和”。连续 $9$ 项中一定包含至少两个完整的三项块，按起点模 $3$ 分类后，完整块的和成等比，公比恰为 $q^3$。",
            r"**易错提醒**：情形①的三个完整块和之比不可能相同，必须排除；最大值不仅要证上界，还要构造说明可取到，本题中取 $q^3=\frac32$ 时第一、四块的非等比部分可自由补足。",
        ],
    ),

    Question(
        id="Q04", year=2026, paper="全国二卷", paper_full="2026年普通高等学校招生全国统一考试数学（全国二卷）",
        qno="8", qtype="单选", score=5, curve="函数", difficulty="中档",
        stem=[
            r"已知 $f(x)$ 是定义域为 $\mathbb R$ 的偶函数，$f(x)+f(x-2)=0$，且当 $x\in\left[\dfrac32,3\right]$ 时，$f(x)=x^2+ax+b$，则（　　）",
        ],
        options=[("A", r"$a=-2,\ b=-3$"), ("B", r"$a=-2,\ b=3$"), ("C", r"$a=-4,\ b=-3$"), ("D", r"$a=-4,\ b=3$")],
        options_twocol=True,
        answer="D", short_answer=r"$a=-4,\ b=3$", fig="q04.png",
        fig_caption=r"$f(x)$ 的图象：偶函数、周期 $4$；浅色带为已知解析式区间 $[3/2,3]$",
        blank_cm=3.2, topics="偶函数；反周期；分段函数；二次函数",
        methods=[
            Method("由偶函数与 $f(x)+f(x-2)=0$ 推出周期和零点", ["M13", "M12", "M05"], [
                r"由 $f(x-2)=-f(x)$ 得 $f(x+2)=-f(x)$，于是 $f(x+4)=f(x)$，$f$ 以 $4$ 为周期。",
                r"又 $f(x-2)=f(2-x)$（偶函数），所以 $f(x)+f(2-x)=0$。令 $x=1$，得 $2f(1)=0$，即 $f(1)=0$。",
                r"由周期 $4$ 与偶函数：",
                ("eq", r"f(3)=f(-1)=f(1)=0,\qquad f\left(\frac52\right)=f\left(-\frac32\right)=f\left(\frac32\right)."),
                r"因为 $\dfrac32,\dfrac52\in\left[\dfrac32,3\right]$，二次函数 $f(x)=x^2+ax+b$ 在这两点函数值相等，故其对称轴为",
                ("eq", r"x=\frac{\frac32+\frac52}{2}=2\Longrightarrow -\frac a2=2\Longrightarrow a=-4."),
                r"再由 $f(3)=0$：$9-12+b=0\Rightarrow b=3$。故 $f(x)=x^2-4x+3$，选 D。",
            ]),
            Method("两点定系数：直接代入 $f(3)=0$ 与 $f(3/2)=f(5/2)$", ["M13", "M05"], [
                r"由 $f(x+2)=-f(x)$ 与偶性，$f(3)=f(-1)=f(1)$；在 $f(x)+f(2-x)=0$ 中取 $x=1$，得 $f(1)=0$，故 $f(3)=0$。",
                r"$f(3/2)=f(-3/2)=f(5/2)$（周期 $4$ 与偶性），代入 $f(x)=x^2+ax+b$：",
                ("eq", r"\frac94+\frac32a+b=\frac{25}4+\frac52a+b\Longrightarrow -a=4\Longrightarrow a=-4."),
                r"再由 $f(3)=9+3a+b=0$ 得 $b=3$。选 D。",
            ]),
        ],
        notes=[
            r"**方法点评**：抽象函数给出“偶函数 + 反周期 $2$”，组合后必有周期 $4$ 且 $f(1)=0$；再把不同点“搬运”回已知解析式的区间 $[3/2,3]$ 内，就能定出 $a,b$。",
            r"**易错提醒**：由 $f(x)+f(x-2)=0$ 得 $f(x+2)=-f(x)$，周期是 $4$ 而不是 $2$；不要漏掉 $f(1)=0$。",
        ],
    ),

    Question(
        id="Q05", year=2026, paper="全国二卷", paper_full="2026年普通高等学校招生全国统一考试数学（全国二卷）",
        qno="14", qtype="填空", score=5, curve="立体几何", difficulty="较难",
        stem=[
            r"已知球 $O$ 的体积为 $4\sqrt3\pi$，$A,B,C,D$ 四点均在球 $O$ 的球面上，$\triangle ABC$ 为等边三角形，$DA=DB=DC=\sqrt2$，则 $\triangle ABC$ 的面积为 $\underline{\qquad\qquad}$。",
        ],
        answer=r"$\dfrac{5\sqrt3}{4}$", short_answer=r"$\frac{5\sqrt3}{4}$", fig="q05.png",
        fig_caption=r"球心 $O$ 与 $D$ 都在 $\triangle ABC$ 外心 $M$ 的法线上；设底面外接圆半径 $r$，列 $r^2+OM^2=3$、$r^2+DM^2=2$、$|OD|=\sqrt3$",
        blank_cm=3.4, topics="球的体积；球内接四面体；截面圆；勾股定理",
        methods=[
            Method("轴截面法：球心、底面外心、顶点 $D$ 共线", ["M03", "M04", "M02"], [
                r"由 $\dfrac43\pi R^3=4\sqrt3\pi$ 得 $R^3=3\sqrt3$，故 $R=\sqrt3$。",
                r"设等边 $\triangle ABC$ 的外接圆半径为 $r$，外心为 $M$。因为 $DA=DB=DC$，所以 $D$ 在平面 $ABC$ 的垂线上，且垂足为 $M$；又球心 $O$ 到 $A,B,C$ 距离相等，$O$ 也在过 $M$ 的垂线上。因此 $O,M,D$ 共线。",
                r"设 $OM=h$，$DM=t$（均按到平面的有向距离），则 $r^2+h^2=R^2=3$，$r^2+t^2=DA^2=2$。相减得 $h^2-t^2=1$。",
                r"又 $D$ 在球面上，$OD=R=\sqrt3$；因 $O,M,D$ 共线，$|h-t|=\sqrt3$。于是",
                ("eq", r"h^2-t^2=(h-t)(h+t)=1\Longrightarrow |h+t|=\frac1{\sqrt3}."),
                r"解得 $|t|=\dfrac1{\sqrt3}$（具体地 $t=\pm\dfrac1{\sqrt3}$，$h=\mp\dfrac2{\sqrt3}$），所以",
                ("eq", r"r^2=2-t^2=2-\frac13=\frac53."),
                r"等边三角形边长 $a=\sqrt3\,r$，面积",
                ("eq", r"S_{\triangle ABC}=\frac{\sqrt3}{4}a^2=\frac{\sqrt3}{4}\cdot3r^2=\frac{3\sqrt3}{4}\cdot\frac53=\frac{5\sqrt3}{4}."),
            ]),
            Method("坐标法：把球心放在原点", ["M02", "M03"], [
                r"设球心 $O(0,0,0)$，$M(0,0,h)$，$\triangle ABC$ 所在平面为 $z=h$，外接圆半径 $r$，则 $r^2+h^2=3$。设 $D(0,0,h+t)$，由 $DA^2=r^2+t^2=2$。",
                r"$D$ 在球面上：$h+t=\pm\sqrt3$。与 $r^2+h^2=3$、$r^2+t^2=2$ 联立：$(h+t)(h-t)=1$，故 $|h-t|=\dfrac1{\sqrt3}$，解得 $|t|=\dfrac1{\sqrt3}$，$r^2=\dfrac53$。",
                r"下同法一，$S=\dfrac{3\sqrt3}{4}r^2=\dfrac{5\sqrt3}{4}$。",
            ]),
        ],
        notes=[
            r"**方法点评**：球内接多面体问题先找“球心—底面外心—顶点”这条法线；把三维问题化为过这条法线的轴截面，再用两次勾股定理和 $OD=R$ 联立。",
            r"**易错提醒**：$D$ 与球心可以在平面 $ABC$ 的同侧或异侧，所以 $h-t$ 取 $\pm\sqrt3$；但只要 $|t|=\frac1{\sqrt3}$ 唯一，$r^2=5/3$ 不变。",
        ],
    ),
]
