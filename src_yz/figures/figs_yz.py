# -*- coding: utf-8 -*-
"""Precise/schematic figures for the selected-hard-questions book (q01-q39, a1-a4)."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import figlib as fl
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, FancyArrowPatch, Arc

OUT = ROOT / "assets_yz" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

INK, MUTED, GRID, FRAME = fl.INK, fl.MUTED, fl.GRID, fl.FRAME
BLUE, RED, MID, LIGHT, PALE = "#1E3A5F", "#B04A3A", "#4C6F91", "#7C97B0", "#D08B7F"
BG1, BG2, BG3 = "#EEF3F8", "#F5E3DE", "#E4EBF2"


def ax_style(ax, xlim, ylim, title=None, grid=True, axes=True):
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    if grid:
        ax.grid(True, color=GRID, linewidth=0.65)
        ax.set_axisbelow(True)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    for sp in ["left", "bottom"]:
        ax.spines[sp].set_color(FRAME); ax.spines[sp].set_linewidth(0.8)
    ax.tick_params(colors=MUTED, labelsize=8.5)
    if not axes:
        ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(False)
    if title:
        ax.set_title(title, fontsize=10.2, color=INK, pad=7, loc="left", fontweight="bold")
    return ax


def plot(ax, f, xr, color=BLUE, lw=2.2, ls="-", n=500, label=None, z=4):
    x = np.linspace(xr[0], xr[1], n)
    y = f(x)
    ax.plot(x, y, color=color, lw=lw, ls=ls, label=label, zorder=z)


def hline(ax, y, color=MID, lw=1.2, ls=(0, (5, 4)), label=None):
    xl = ax.get_xlim()
    ax.plot(xl, [y, y], color=color, lw=lw, ls=ls, label=label, zorder=2)


def vline(ax, x, color=FRAME, lw=1.0, ls=(0, (4, 4))):
    yl = ax.get_ylim(); ax.plot([x, x], yl, color=color, lw=lw, ls=ls, zorder=1)


def pt(ax, x, y, label=None, color=INK, offset=(6, 6), fs=9, size=30, ha="left", va="bottom"):
    ax.scatter([x], [y], s=size, color=color, zorder=8, edgecolors="white", linewidths=0.8)
    if label:
        ax.annotate(label, xy=(x, y), xytext=offset, textcoords="offset points", ha=ha, va=va,
                    color=color, fontsize=fs, zorder=9,
                    bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.75))


def legend(ax, loc="upper right", fs=8.0, ncol=1):
    ax.legend(loc=loc, fontsize=fs, ncol=ncol, frameon=True, facecolor="white", edgecolor="none", framealpha=0.9)


def save(fig, name):
    fl.save(fig, OUT / name, dpi=180)


def text_table(ax, rows, col_widths, header=True, bbox=(0, 0, 1, 1), fs=9.5, highlight=None, cell_h=0.16):
    """Draw a simple bordered table fully inside bbox=(x0,y0,x1,y1)."""
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    n = len(rows); m = len(rows[0]); total = sum(col_widths)
    rel = [0.0]
    for w in col_widths:
        rel.append(rel[-1] + w / total)
    x0, y0, x1, y1 = bbox; W = x1 - x0; H = y1 - y0
    xs = [x0 + r * W for r in rel]
    h = H / n
    for i, row in enumerate(rows):
        y = y1 - (i + 1) * h
        for j, val in enumerate(row):
            fc = "white"
            if highlight and (i, j) in highlight:
                fc = BG3
            if header and i == 0:
                fc = BG1
            ax.add_patch(Rectangle((xs[j], y), xs[j + 1] - xs[j], h, facecolor=fc,
                                   edgecolor="#C7D2DE", linewidth=0.8, zorder=1))
            ax.text((xs[j] + xs[j + 1]) / 2, y + h / 2, str(val), ha="center", va="center",
                    fontsize=fs, color=INK, fontweight="bold" if (header and i == 0) else "normal", zorder=3)


# ---------------- 2026
def q01():
    from mpl_toolkits.mplot3d import Axes3D  # noqa
    fig = plt.figure(figsize=(9.4, 4.4), dpi=180); fig.patch.set_facecolor("white")
    ax = fig.add_subplot(111, projection="3d")
    for sp in [ax.xaxis, ax.yaxis, ax.zaxis]:
        sp.set_tick_params(labelsize=7, colors=MUTED)
    ax.set_facecolor("white")
    vals = [-2, -1, 1, 2]
    pts = [(x, y, z) for x in vals for y in vals for z in vals]
    keep = [p for p in pts if p != (1, 1, 1)]
    ax.scatter([p[0] for p in keep], [p[1] for p in keep], [p[2] for p in keep], s=18, color=BLUE, alpha=0.75, label=r"$\Omega$（63 点）")
    ax.scatter([1], [1], [1], s=80, color=RED, label=r"去掉 $P(1,1,1)$")
    ax.set_title(r"全集 $U$ 的 $64$ 个点与去掉的点 $P(1,1,1)$；$X=x_1+x_2+x_3$", fontsize=9.6, color=INK, pad=2)
    ax.view_init(elev=22, azim=32)
    ax.legend(loc="upper left", fontsize=8, frameon=False)
    save(fig, "q01.png")


def q02():
    fig, ax = plt.subplots(figsize=(6.4, 5.6), dpi=180)
    ax_style(ax, (-2.4, 3.0), (-1.5, 3.4), "三单位圆与直线 $y=kx+b$：比较三个圆心到直线的距离", grid=True)
    ax.set_aspect("equal", adjustable="box")
    centers = [(-1, 0), (1, 0), (0, np.sqrt(3))]
    for (cx, cy), col, lab in zip(centers, [BLUE, MID, RED], ["C1", "C2", "C3"]):
        ax.add_patch(Circle((cx, cy), 1, facecolor="none", edgecolor=col, lw=2.0))
        pt(ax, cx, cy, lab, color=col, offset=(4, 4), fs=8.5)
    x = np.linspace(-2.2, 2.8, 200)
    ax.plot(x, 2*x, color=INK, lw=1.5, label=r"例：$b=0,k=2$")
    ax.plot([-1, 1, 0, -1], [0, 0, np.sqrt(3), 0], color=FRAME, lw=1.0, ls="--")
    legend(ax, "lower right", 8)
    save(fig, "q02.png")


def q03():
    fig, ax = plt.subplots(figsize=(9.4, 4.3), dpi=180)
    ax_style(ax, (0, 1), (0, 1), r"每三项一块：$B_n$ 之和为 $2n$；连续 $9$ 项按起点模 $3$ 分类", grid=False, axes=False)
    # draw 18 positions as boxes
    n = 18; x0, y0, w = 0.04, 0.62, 0.052
    for i in range(n):
        c = BG2 if 2 <= i+1 <= 10 else "white"
        if i+1 in (2,):
            c = BG3
        ax.add_patch(Rectangle((x0 + i*w, y0), w, 0.13, facecolor=c, edgecolor="#C7D2DE", lw=0.8))
        ax.text(x0 + (i+0.5)*w, y0+0.065, str(i+1), ha="center", va="center", fontsize=8.3, color=INK)
    # highlight a2..a10
    ax.annotate(r"连续 9 项 $a_2,\dots,a_{10}$（$k=2$）", xy=(x0+6*w, y0+0.13), xytext=(0.02, 0.84),
                fontsize=9.2, color=INK, arrowprops=dict(arrowstyle="->", color=MID, lw=1.2))
    # blocks
    for b in range(6):
        xs = x0 + (3*b)*w
        ax.plot([xs, xs+3*w], [0.56, 0.56], color=MID, lw=1.2)
        ax.text(xs+1.5*w, 0.51, f"$B_{b+1}$：和 {2*(b+1)}", ha="center", va="top", fontsize=8.2, color=BLUE)
    ax.text(0.04, 0.32, r"完整块和之比为 $q^3$：$k\equiv2$ 时 $\frac{B_{m+3}}{B_{m+2}}=q^3\leq\frac{3}{2}$；$k\equiv0$ 时 $\frac{B_{m+2}}{B_{m+1}}=q^3\leq\frac{3}{2}$", fontsize=9.4, color=INK)
    ax.text(0.04, 0.14, r"故 $q^3\leq\frac{3}{2}$，$q_{\max}=\sqrt[3]{\frac{3}{2}}=\frac{\sqrt[3]{12}}{2}$；取 $k=2$ 可构造达到。", fontsize=9.4, color=INK)
    save(fig, "q03.png")


def q04():
    fig, ax = plt.subplots(figsize=(7.6, 4.3), dpi=180)
    ax_style(ax, (-2.5, 4.8), (-1.55, 1.55),
             r"$f(x)$ 的图象：偶函数、周期 $4$；浅色带为已知区间 $[3/2,3]$", grid=True)

    def fv(x):
        r = (x + 2) % 4 - 2
        u = abs(r)
        return np.where(u <= 1, 1 - u ** 2, u ** 2 - 4 * u + 3)

    ax.axvspan(1.5, 3.0, color=BG2, alpha=0.55, zorder=0, label="已知区间")
    xs = np.linspace(-2.45, 4.65, 900)
    ax.plot(xs, fv(xs), color=BLUE, lw=2.2, label=r"$y=f(x)$", zorder=4)
    xs2 = np.linspace(1.5, 3.0, 150)
    ax.plot(xs2, fv(xs2), color=RED, lw=2.4, zorder=5, label=r"$[3/2,3]$ 上的解析式")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    vline(ax, 1, color=FRAME, lw=0.8, ls=":")
    vline(ax, 3, color=FRAME, lw=0.8, ls=":")
    pt(ax, 1, 0, r"$(1,0)$", color=BLUE, offset=(4, 8), fs=8.3)
    pt(ax, 3, 0, r"$(3,0)$", color=RED, offset=(4, 8), fs=8.3)
    legend(ax, "lower right", 7.4)
    save(fig, "q04.png")


def q05():
    fig, ax = plt.subplots(figsize=(6.2, 5.4), dpi=180)
    ax_style(ax, (-2.4, 2.4), (-2.1, 2.35),
             r"轴截面：$R=OA=\sqrt{3}$，$r=MA=\sqrt{5/3}$，$OM=\frac{2}{\sqrt{3}}$，$DM=\frac{1}{\sqrt{3}}$",
             grid=True)
    ax.set_aspect("equal", adjustable="box")
    R = np.sqrt(3)
    ax.add_patch(Circle((0, 0), R, facecolor="none", edgecolor=BLUE, lw=2.0))
    O = (0.0, 0.0)
    h = 2 / np.sqrt(3)
    r = np.sqrt(5 / 3)
    D = (0.0, R)
    M = (0.0, h)
    A = (r, h)
    ax.plot([-r, r], [h, h], color=INK, lw=1.4)
    ax.plot([0, 0], [-1.95, 1.95], color=FRAME, lw=0.9, ls="--")
    ax.plot([O[0], A[0]], [O[1], A[1]], color=MID, lw=1.5, ls="--", label=r"$OA=R=\sqrt{3}$")
    ax.plot([D[0], A[0]], [D[1], A[1]], color=RED, lw=2.0, label=r"$DA=\sqrt{2}$")
    ax.plot([O[0], M[0]], [O[1], M[1]], color=MID, lw=1.2, ls=":")
    ax.plot([M[0], D[0]], [M[1], D[1]], color=MID, lw=1.2, ls=":")
    pt(ax, *O, "O", color=BLUE, offset=(-15, -13), fs=9.5)
    pt(ax, *D, "D", color=RED, offset=(-16, 1), fs=9.5)
    pt(ax, *A, "A", color=INK, offset=(4, 2), fs=9.0)
    pt(ax, *M, "M", color=MUTED, offset=(4, -12), fs=8.5)
    ax.text(0.10, h - 0.26, r"平面 $ABC$", color=INK, fontsize=8.5)
    ax.text(-2.25, -1.95, r"$r^2+OM^2=3,\ r^2+DM^2=2,\ OD=\sqrt{3}$", fontsize=8.8, color=INK)
    legend(ax, "lower right", 7.8)
    save(fig, "q05.png")


# ---------------- 2025
def q06():
    fig, ax = plt.subplots(figsize=(8.6, 4.3), dpi=180)
    ax_style(ax, (0, 11), (-12, 14), r"令公共值为 $t$：$L_x=(t-2)\ln2$，$L_y=(t-3)\ln3$，$L_z=(t-5)\ln5$")
    t = np.linspace(0, 11, 300)
    ax.plot(t, (t-2)*np.log(2), color=BLUE, lw=2.2, label=r"$\ln x$")
    ax.plot(t, (t-3)*np.log(3), color=RED, lw=2.2, label=r"$\ln y$")
    ax.plot(t, (t-5)*np.log(5), color=MID, lw=2.2, label=r"$\ln z$")
    for tv, lab in [(4.709, r"$t_{xy}$"), (7.269, r"$t_{xz}$"), (9.30, r"$t_{zy}$")]:
        vline(ax, tv, color=FRAME, lw=1.0, ls=":")
        ax.text(tv+0.08, 12.5, lab, fontsize=8.2, color=MUTED)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "upper left", 8)
    save(fig, "q06.png")


def q07():
    # exact shape for C=90, A=75, B=15, AB=sqrt2, scaled by 1.8
    s = 1.8
    c = np.sqrt(2) * s
    a = c * np.sin(np.deg2rad(75))
    b = c * np.sin(np.deg2rad(15))
    fig, ax = plt.subplots(figsize=(7.6, 3.4), dpi=180)
    ax_style(ax, (-0.25, 3.25), (-0.32, 1.05),
             r"$\triangle ABC$ 示意图（各边按题设比例绘制）", grid=False, axes=False)
    ax.set_aspect("equal", adjustable="box")
    C = (0.0, 0.0); A = (0.0, b); B = (a, 0.0)
    ax.add_patch(Polygon([C, A, B], closed=True, fill=False, edgecolor=BLUE, lw=2.0))
    ax.plot([0, 0.12, 0.12], [0.12, 0.12, 0], color=MUTED, lw=0.9)
    ax.text(-0.15, -0.14, "C", fontsize=10, color=INK)
    ax.text(-0.15, b + 0.02, "A", fontsize=10, color=INK)
    ax.text(a + 0.04, -0.14, "B", fontsize=10, color=INK)
    ax.text(a * 0.52, -0.05, r"$a$", ha="center", va="top", fontsize=9.5, color=RED)
    ax.text(-0.07, b * 0.5, r"$b$", ha="right", va="center", fontsize=9.5, color=RED)
    ax.text(a * 0.50 - 0.10, b * 0.50 + 0.07, r"$c$", ha="center", va="bottom", fontsize=9.5, color=RED)
    save(fig, "q07.png")


def q08():
    fig, ax = plt.subplots(figsize=(8.8, 3.8), dpi=180)
    ax_style(ax, (0, 1), (0, 1), r"5 个球、3 次有放回抽取：记 $X$ 为至少被取出一次的球的个数", grid=False, axes=False)
    for i in range(5):
        ax.add_patch(Circle((0.09 + i*0.10, 0.62), 0.035, facecolor=BG1, edgecolor=BLUE, lw=1.5))
        ax.text(0.09 + i*0.10, 0.62, str(i+1), ha="center", va="center", fontsize=11, color=INK)
    for j in range(3):
        ax.add_patch(Rectangle((0.55 + j*0.12, 0.52), 0.08, 0.2, facecolor="white", edgecolor=MID, lw=1.4))
        ax.text(0.59 + j*0.12, 0.62, f"第{j+1}次", ha="center", va="center", fontsize=8.2, color=INK)
    ax.text(0.05, 0.30, r"对每个球 $i$，用指示变量 $I_i$ 表示它是否至少出现一次，则 $X=\sum_{i=1}^{5}I_i$", fontsize=10.5, color=INK)
    save(fig, "q08.png")


def q09():
    fig, ax = plt.subplots(figsize=(5.4, 5.0), dpi=180)
    ax_style(ax, (-1.4, 1.4), (-1.4, 1.4), r"单位圆与角 $\alpha$ 的终边（$0<\alpha<\pi$）", grid=True)
    ax.set_aspect("equal", adjustable="box")
    ax.add_patch(Circle((0, 0), 1, facecolor="none", edgecolor=BLUE, lw=1.8))
    P = (-0.6, 0.8)
    ax.plot([0, P[0]], [0, P[1]], color=RED, lw=2.0)
    ax.plot([P[0], P[0]], [0, P[1]], color=FRAME, lw=0.9, ls="--")
    ax.plot([0, P[0]], [0, 0], color=FRAME, lw=0.9, ls="--")
    pt(ax, *P, "P", color=RED, offset=(6, 4), fs=8.8)
    ax.add_patch(Arc((0, 0), 1.2, 1.2, theta1=0, theta2=126.87, color=MID, lw=1.2))
    ax.text(-0.95, 1.12, r"$\alpha$", fontsize=10, color=MID)
    legend_dummy = None
    save(fig, "q09.png")


def q10():
    fig, ax = plt.subplots(figsize=(6.2, 6.4), dpi=180)
    ax_style(ax, (-4.6, 4.6), (-0.5, 9.4),
             r"轴截面：宽 $8$、高 $9$ 的矩形内有两个半径相等的圆", grid=False, axes=False)
    ax.set_aspect("equal", adjustable="box")
    ax.add_patch(Rectangle((-4, 0), 8, 9, fill=False, edgecolor=INK, lw=2.0))
    r = 2.5
    c1 = (-1.5, 2.5); c2 = (1.5, 6.5)
    ax.add_patch(Circle(c1, r, facecolor=BG2, edgecolor=RED, lw=2.0))
    ax.add_patch(Circle(c2, r, facecolor=BG1, edgecolor=BLUE, lw=2.0))
    ax.plot([c1[0], c2[0]], [c1[1], c2[1]], color=MID, lw=1.3, ls="--")
    ax.plot([c1[0], c2[0]], [c1[1], c1[1]], color=MID, lw=1.1)
    ax.plot([c2[0], c2[0]], [c1[1], c2[1]], color=MID, lw=1.1)
    ax.text(0.0, c1[1] - 0.38, r"$8-2r$", ha="center", va="top", fontsize=9.2, color=INK)
    ax.text(c2[0] + 0.18, (c1[1] + c2[1]) / 2, r"$9-2r$", va="center", fontsize=9.2, color=INK)
    ax.text(-0.28, (c1[1] + c2[1]) / 2 + 0.15, r"$2r$", ha="right", va="center", fontsize=9.2, color=RED)
    ax.scatter([c1[0], c2[0]], [c1[1], c2[1]], s=20, color=INK, zorder=7)
    save(fig, "q10.png")


# ---------------- 2024
def q11():
    # exact proportions: B=60, b^2=9ac/4 (A obtuse, C acute)
    c = 1.2
    r = (13 + np.sqrt(105)) / 8  # a/c
    a = r * c
    b = np.sqrt(2.25 * a * c)
    B = (0.0, 0.0); A = (c, 0.0)
    C = (a * np.cos(np.pi / 3), a * np.sin(np.pi / 3))
    fig, ax = plt.subplots(figsize=(4.9, 5.4), dpi=180)
    ax_style(ax, (-0.35, 2.35), (-0.35, 3.35),
             r"$\triangle ABC$ 示意图（$B=60^\circ$，$b^2=\frac{9}{4}ac$）", grid=False, axes=False)
    ax.set_aspect("equal", adjustable="box")
    ax.add_patch(Polygon([B, A, C], closed=True, fill=False, edgecolor=BLUE, lw=2.1))
    ax.add_patch(Arc(B, 0.62, 0.62, theta1=0, theta2=60, color=MID, lw=1.0))
    ax.text(0.52, 0.20, r"$60^\circ$", fontsize=8.5, color=MID)
    ax.text(-0.12, -0.14, "B", fontsize=10, color=INK)
    ax.text(A[0] + 0.03, -0.16, "A", fontsize=10, color=INK)
    ax.text(C[0] + 0.04, C[1] + 0.02, "C", fontsize=10, color=INK)
    ax.text(0.52, -0.03, r"$c$", ha="center", va="top", fontsize=9.2, color=RED)
    ax.text((B[0] + C[0]) / 2 - 0.18, (B[1] + C[1]) / 2 + 0.05, r"$a$", fontsize=9.2, color=RED)
    ax.text((A[0] + C[0]) / 2 + 0.08, (A[1] + C[1]) / 2, r"$b$", fontsize=9.2, color=RED)
    save(fig, "q11.png")


def q12():
    fig, ax = plt.subplots(figsize=(5.8, 5.4), dpi=180)
    ax_style(ax, (-3.0, 3.0), (-5.0, 1.2), r"圆 $C:x^2+(y+2)^2=5$，定点 $P(1,-2)$；过 $P$ 的最短弦垂直于 $CP$", grid=True)
    ax.set_aspect("equal", adjustable="box")
    ax.add_patch(Circle((0, -2), np.sqrt(5), facecolor="none", edgecolor=BLUE, lw=2.0))
    pt(ax, 0, -2, "C(0,-2)", color=BLUE, offset=(-34, -12), fs=8.2)
    pt(ax, 1, -2, "P(1,-2)", color=RED, offset=(4, -12), fs=8.2)
    ax.plot([0, 1], [-2, -2], color=MID, lw=1.6)
    # vertical chord x=1: (1, -2 +- sqrt(4)=2) => (1,0),(1,-4)
    ax.plot([1, 1], [-4, 0], color=RED, lw=2.0, label="最短弦 $x=1$，长 $4$")
    pt(ax, 1, 0, "A", color=RED, offset=(4, 3), fs=8.4); pt(ax, 1, -4, "B", color=RED, offset=(4, -10), fs=8.4)
    legend(ax, "lower left", 7.8)
    save(fig, "q12.png")


def q13():
    fig, ax = plt.subplots(figsize=(8.6, 3.8), dpi=180)
    rows = [["z", "1", "2", "3", "4", "5", "6"], ["满足条件的有序 (x,y) 数", "2", "10", "16", "16", "10", "2"]]
    text_table(ax, rows, [3.2, 1, 1, 1, 1, 1, 1], bbox=(0.02, 0.30, 0.98, 0.95), fs=11, highlight={(1, 3), (1, 4)})
    ax.text(0.5, 0.12, r"按第三次取到的数字 $z$ 分类计数（$x,y$ 有序）", ha="center", fontsize=10.5, color=INK, transform=ax.transAxes)
    save(fig, "q13.png")


def q14():
    fig, ax = plt.subplots(figsize=(7.4, 4.3), dpi=180)
    ax_style(ax, (0, 21), (0.5, 30000), r"递推下界序列 $g_n$（对数纵轴）")
    ax.set_yscale("log")
    n = np.arange(1, 21); g = [1, 2]
    while len(g) < 20: g.append(g[-1]+g[-2])
    ax.plot(n, g, "-o", color=BLUE, ms=4, lw=1.8, label=r"$g_n$")
    hline(ax, 100, color=RED, ls="--", label="100"); hline(ax, 1000, color=MID, ls=":", label="1000")
    legend(ax, "upper left", 8)
    save(fig, "q14.png")


def q15():
    fig, ax = plt.subplots(figsize=(6.8, 5.0), dpi=180)
    ax_style(ax, (-2.0, 3.2), (-1.5, 1.5), r"曲线 $y^2=\frac{x^2(8-x^2)}{(x+2)^2}$（$x>-2$）", grid=True)
    ax.set_aspect("equal", adjustable="box")
    x = np.linspace(-1.95, 2*np.sqrt(2)-1e-4, 600)
    y2 = x**2*(8-x**2)/(x+2)**2; y = np.sqrt(np.maximum(y2, 0))
    ax.plot(x, y, color=BLUE, lw=2.2, label=r"曲线 $C$"); ax.plot(x, -y, color=BLUE, lw=2.2)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-"); vline(ax, -2, color=FRAME, lw=0.9, ls="--")
    pt(ax, 0, 0, "O", color=INK, offset=(-10, -12), fs=8.5)
    pt(ax, 2, 0, "F(2,0)", color=RED, offset=(4, -12), fs=8.2)
    pt(ax, 2*np.sqrt(2), 0, r"$(2\sqrt{2},0)$", color=RED, offset=(-20, 8), fs=8.0)
    legend(ax, "upper right", 7.6)
    save(fig, "q15.png")


def q16():
    fig, ax = plt.subplots(figsize=(7.2, 4.0), dpi=180)
    ax_style(ax, (-0.5, 3.5), (0, 13.5), r"固定甲的出牌顺序：乙的 $24$ 种排列中甲胜 $k$ 局的种数", grid=False)
    ks = [0, 1, 2, 3]; vals = [1, 11, 11, 1]
    ax.bar(ks, vals, color=[BLUE, MID, LIGHT, RED], width=0.55)
    for k, v in zip(ks, vals):
        ax.text(k, v + 0.3, str(v), ha="center", va="bottom", fontsize=10, color=INK)
    ax.set_xticks(ks)
    ax.set_xlabel(r"甲胜的局数 $k$", fontsize=9)
    save(fig, "q16.png")


def q17():
    fig, ax = plt.subplots(figsize=(6.2, 4.6), dpi=180)
    rows = [["11", "21", "31", "40"], ["12", "22", "33", "42"], ["13", "22", "33", "43"], ["15", "24", "34", "44"]]
    text_table(ax, rows, [1, 1, 1, 1], header=False, bbox=(0.05, 0.15, 0.95, 0.95), fs=15, highlight={(0, 1), (1, 2), (2, 3), (3, 0)})
    ax.text(0.5, 0.04, r"共 $4!=24$ 种选法；阴影为其中一种取法", ha="center", fontsize=10.5, color=INK, transform=ax.transAxes)
    save(fig, "q17.png")


# ---------------- 2023
def q18():
    fig, ax = plt.subplots(figsize=(5.8, 5.2), dpi=180)
    ax_style(ax, (-2.35, 2.35), (-1.75, 2.75),
             r"轴截面：$AM=\sqrt{3}$，$OM=1$，$OA=OS=R=2$", grid=False, axes=False)
    ax.set_aspect("equal", adjustable="box")
    O = (0.0, 0.5); M = (0.0, -0.5); A = (np.sqrt(3), -0.5); S = (np.sqrt(3), 1.5)
    ax.add_patch(Circle(O, 2, facecolor="none", edgecolor=BLUE, lw=2.0))
    ax.plot([O[0], M[0]], [O[1], M[1]], color=FRAME, lw=1.0, ls="--")
    ax.plot([M[0], A[0]], [M[1], A[1]], color=MID, lw=1.5)
    ax.plot([A[0], S[0]], [A[1], S[1]], color=RED, lw=2.2, label=r"$SA$")
    ax.plot([O[0], A[0]], [O[1], A[1]], color=MID, lw=1.4, ls="--", label=r"$OA=R=2$")
    ax.plot([O[0], S[0]], [O[1], S[1]], color=INK, lw=1.4, ls=":", label=r"$OS=R=2$")
    ax.plot([-1.95, 1.95], [M[1], M[1]], color=FRAME, lw=0.9, ls=":")
    pt(ax, *O, "O", color=BLUE, offset=(-16, 2)); pt(ax, *M, "M", color=MUTED, offset=(-18, -10), fs=8.5)
    pt(ax, *A, "A", color=INK, offset=(4, -10), fs=8.8); pt(ax, *S, "S", color=RED, offset=(4, -2), fs=9.0)
    ax.text(0.08, M[1] - 0.16, r"平面 $ABC$", fontsize=8.4, color=INK)
    legend(ax, "upper left", 7.8)
    save(fig, "q18.png")


def q19():
    fig, ax = plt.subplots(figsize=(5.8, 5.0), dpi=180)
    ax_style(ax, (-1.5, 1.8), (-1.2, 1.3), r"$D$ 在以 $OP$ 为直径的圆上；求 $\overrightarrow{PA}\cdot\overrightarrow{PD}$ 的最值", grid=True)
    ax.set_aspect("equal", adjustable="box")
    ax.add_patch(Circle((0, 0), 1, facecolor="none", edgecolor=BLUE, lw=2.0))
    ax.add_patch(Circle((np.sqrt(2)/2, 0), np.sqrt(2)/2, facecolor="none", edgecolor=MID, lw=1.2, ls="--"))
    P = (np.sqrt(2), 0); A = (np.sqrt(2)/2, np.sqrt(2)/2)
    D = (np.sqrt(2)/2 - 0.5, 0.5)
    ax.plot([P[0], A[0]], [P[1], A[1]], color=RED, lw=1.8)
    ax.plot([P[0], D[0]], [P[1], D[1]], color=MID, lw=1.6)
    ax.plot([O := 0, D[0]], [0, D[1]], color=FRAME, lw=0.9, ls=":")
    ax.plot([P[0], D[0]], [P[1], D[1]], color=INK, lw=0.9, ls=":")
    for x, y, lab, col, off in [(0, 0, "O", BLUE, (-10, -12)), (P[0], P[1], "P", RED, (4, -10)), (A[0], A[1], "A", RED, (4, 4)),
                                (D[0], D[1], "D", MID, (5, 4)), (0.5, 0.5, r"$A$（弧）", LIGHT, (-60, 18))]:
        if lab == r"$A$（弧）": continue
        pt(ax, x, y, lab, color=col, offset=off, fs=8.8)
    save(fig, "q19.png")


def q20():
    fig, ax = plt.subplots(figsize=(7.4, 4.2), dpi=180)
    ax_style(ax, (-1.2, 3.2), (-1.4, 1.5), r"$y=-\sin2x$ 与 $y=\frac{x-1}{2}$ 的图象")
    plot(ax, lambda x: -np.sin(2*x), (-1, 3), BLUE, lw=2.0, label=r"$y=-\sin2x$")
    plot(ax, lambda x: (x-1)/2, (-1, 3), RED, lw=2.0, label=r"$y=\frac{x-1}{2}$")
    roots = [0.2045, 1.7678, 2.6545]
    for r in roots: pt(ax, r, (r-1)/2, "", color=INK, size=28)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "lower left", 8)
    save(fig, "q20.png")


def q21():
    fig, ax = plt.subplots(figsize=(6.0, 5.2), dpi=180)
    ax_style(ax, (-3.5, 3.5), (-3.2, 3.5), r"正方体中心 $O$：到棱的最短距离 $2\sqrt{2}$，到顶点 $2\sqrt{3}$", grid=False, axes=False)
    ax.set_aspect("equal", adjustable="box")

    def proj(x, y, z):
        return x + 0.42 * y, z + 0.26 * y

    V = {}
    for x in (-2, 2):
        for y in (-2, 2):
            for z in (-2, 2):
                V[(x, y, z)] = proj(x, y, z)
    edges = []
    for x in (-2, 2):
        for y in (-2, 2):
            edges.append(((x, y, -2), (x, y, 2)))
    for x in (-2, 2):
        for z in (-2, 2):
            edges.append(((x, -2, z), (x, 2, z)))
    for y in (-2, 2):
        for z in (-2, 2):
            edges.append(((-2, y, z), (2, y, z)))
    for a, b in edges:
        ax.plot([V[a][0], V[b][0]], [V[a][1], V[b][1]], color=MID, lw=1.1, alpha=0.9)
    # highlight one edge and one vertex
    E1, E2 = (2, 2, -2), (2, 2, 2)
    ax.plot([V[E1][0], V[E2][0]], [V[E1][1], V[E2][1]], color=RED, lw=2.4)
    M = proj(2, 2, 0); Vv = proj(2, 2, 2); O = (0, 0)
    ax.plot([O[0], M[0]], [O[1], M[1]], color=RED, lw=1.5, ls="--")
    ax.plot([O[0], Vv[0]], [O[1], Vv[1]], color=BLUE, lw=1.5, ls=":")
    ax.scatter([O[0]], [O[1]], s=35, color=INK, zorder=8)
    ax.text(O[0] - 0.1, O[1] - 0.3, "O", fontsize=9.5, ha="right", color=INK)
    ax.scatter([M[0]], [M[1]], s=30, color=RED, zorder=8)
    ax.annotate(r"棱上最近点 $M$：$OM=2\sqrt{2}$", xy=M, xytext=(-3.35, 0.35), textcoords="data",
                fontsize=8.8, color=RED, arrowprops=dict(arrowstyle="->", color=RED, lw=1.0))
    ax.scatter([Vv[0]], [Vv[1]], s=34, color=BLUE, zorder=8)
    ax.annotate(r"顶点 $V$：$OV=2\sqrt{3}$", xy=Vv, xytext=(-2.55, 3.10), textcoords="data",
                fontsize=8.8, color=BLUE, arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.0))
    ax.text(-3.4, -3.05, r"棱长 $4$ 的正方体，$O$ 为中心；棱到 $O$ 的距离取遍 $[2\sqrt{2},\,2\sqrt{3}]$", fontsize=8.7, color=INK)
    save(fig, "q21.png")


def q22():
    fig, ax = plt.subplots(figsize=(6.2, 4.4), dpi=180)
    ax_style(ax, (-0.4, 3.3), (-0.4, 2.9), r"$AB=2$，$\angle A=60^\circ$，$BC=\sqrt{6}$ $\Rightarrow AC=1+\sqrt{3}$；$AD=2$", grid=False, axes=False)
    A = (0.2, 0.2); B = (2.2, 0.2); C = (0.2 + (1+np.sqrt(3))*0.95*np.cos(np.pi/3), 0.2 + (1+np.sqrt(3))*0.95*np.sin(np.pi/3))
    # D on BC with BD:DC = AB:AC = 2:(1+sqrt3)
    t = 2/(2 + 1 + np.sqrt(3)); D = (B[0] + t*(C[0]-B[0]), B[1] + t*(C[1]-B[1]))
    ax.add_patch(Polygon([A, B, C], closed=True, fill=False, edgecolor=BLUE, lw=2.0))
    ax.plot([A[0], D[0]], [A[1], D[1]], color=RED, lw=1.8)
    ax.text(A[0]-0.12, A[1]-0.1, "A", fontsize=10); ax.text(B[0]+0.03, B[1]-0.13, "B", fontsize=10); ax.text(C[0], C[1]+0.07, "C", fontsize=10); ax.text(D[0]+0.02, D[1]+0.04, "D", fontsize=9, color=RED)
    ax.text(0.5, 0.18, r"$60^\circ$", fontsize=8.5, color=MUTED)
    ax.text(1.05, 0.08, r"$2$", fontsize=9, color=BLUE)
    ax.text(0.95, 1.45, r"$AD=2$", fontsize=9, color=RED)
    save(fig, "q22.png")


def q23():
    fig, ax = plt.subplots(figsize=(7.6, 3.4), dpi=180)
    ax_style(ax, (0, 1), (0, 1), r"已知两个三角等式，求 $\cos(2\alpha+2\beta)$", grid=False, axes=False)
    boxes = [
        (0.04, 0.55, 0.44, 0.86, r"$\sin(\alpha-\beta)=\frac{1}{3}$", BG1, BLUE),
        (0.04, 0.16, 0.44, 0.47, r"$\cos\alpha\sin\beta=\frac{1}{6}$", BG2, RED),
        (0.58, 0.33, 0.96, 0.69, r"$\cos(2\alpha+2\beta)=?$", "white", INK),
    ]
    for x0, y0, x1, y1, txt, fc, ec in boxes:
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=fc, edgecolor=ec, lw=1.3, zorder=1))
        ax.text((x0 + x1) / 2, (y0 + y1) / 2, txt, ha="center", va="center", fontsize=11.5, color=INK, zorder=3)
    ax.annotate("", xy=(0.57, 0.52), xytext=(0.45, 0.68), arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.2))
    ax.annotate("", xy=(0.57, 0.48), xytext=(0.45, 0.31), arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.2))
    ax.text(0.50, 0.60, "和差角", fontsize=8.0, color=MUTED, ha="center")
    ax.text(0.50, 0.30, "二倍角", fontsize=8.0, color=MUTED, ha="center")
    save(fig, "q23.png")


def q24():
    fig, axs = plt.subplots(1, 2, figsize=(9.4, 4.2), dpi=180)
    ax = axs[0]
    ax_style(ax, (-0.25, 1.45), (-0.25, 1.55), r"单位正方体内接正四面体（棱长 $\sqrt{2}$）", grid=False, axes=False)
    ax.set_aspect("equal", adjustable="box")

    def proj(x, y, z):
        return x + 0.42 * y, z + 0.26 * y

    V = {}
    for x in (0, 1):
        for y in (0, 1):
            for z in (0, 1):
                V[(x, y, z)] = proj(x, y, z)
    edges = []
    for x in (0, 1):
        for y in (0, 1):
            edges.append(((x, y, 0), (x, y, 1)))
    for x in (0, 1):
        for z in (0, 1):
            edges.append(((x, 0, z), (x, 1, z)))
    for y in (0, 1):
        for z in (0, 1):
            edges.append(((0, y, z), (1, y, z)))
    for a, b in edges:
        ax.plot([V[a][0], V[b][0]], [V[a][1], V[b][1]], color=MID, lw=1.0, alpha=0.85)
    tet = [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
    for i in range(4):
        for j in range(i + 1, 4):
            a, b = tet[i], tet[j]
            ax.plot([V[a][0], V[b][0]], [V[a][1], V[b][1]], color=RED, lw=1.9)
    for v in tet:
        ax.scatter([V[v][0]], [V[v][1]], s=26, color=RED, zorder=6)
    ax.text(0.08, -0.20, r"取交替顶点，6 条棱均为面对角线，长 $\sqrt{1^2+1^2}=\sqrt{2}$", fontsize=8.5, color=INK)
    ax = axs[1]
    ax_style(ax, (-0.8, 0.8), (-0.95, 0.8), r"垂直体对角线截面：正六边形内切圆", grid=False, axes=False)
    ax.set_aspect("equal", adjustable="box")
    th = np.linspace(0, 2 * np.pi, 7)[:-1] + np.pi / 6
    Rhex = 1 / np.sqrt(2)
    ax.add_patch(Polygon(np.c_[Rhex * np.cos(th), Rhex * np.sin(th)], closed=True, fill=False, edgecolor=BLUE, lw=1.8))
    rho = np.sqrt(6) / 4
    ax.add_patch(Circle((0, 0), rho, facecolor="none", edgecolor=RED, lw=1.8))
    ax.add_patch(Circle((0, 0), 0.6, facecolor=BG2, edgecolor=RED, lw=1.0, ls="--"))
    ax.text(0, -0.82, r"$\rho=\frac{\sqrt{6}}{4}\approx0.612>0.6$", ha="center", fontsize=8.8, color=INK)
    save(fig, "q24.png")


def q25():
    fig, ax = plt.subplots(figsize=(6.8, 4.0), dpi=180)
    ax_style(ax, (0, 5), (-100, 15), r"等比数列前 $n$ 项和的片段 $S_2,S_4,S_6,S_8$（示意图）", grid=False)
    labels = [r"$S_2$", r"$S_4$", r"$S_6$", r"$S_8$"]; vals = [-1, -5, -21, -85]
    ax.bar(range(1, 5), vals, color=[BLUE, MID, LIGHT, RED], width=0.5)
    ax.set_xticks(range(1, 5)); ax.set_xticklabels(labels)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    save(fig, "q25.png")


def q26():
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.0), dpi=180)
    ax = axs[0]
    ax_style(ax, (-0.4, 3.4), (0, 4.4), r"三次发送中收到 $1$ 的个数 $k$ 的组合数 $\mathrm{C}_3^k$", grid=False)
    ks = [0, 1, 2, 3]; cs = [1, 3, 3, 1]
    ax.bar(ks, cs, color=[LIGHT, LIGHT, MID, BLUE], width=0.55)
    for k, c in zip(ks, cs):
        ax.text(k, c + 0.1, str(c), ha="center", va="bottom", fontsize=10, color=INK)
    ax.set_xticks(ks); ax.set_xlabel(r"$k$", fontsize=9); ax.set_ylabel("出现方式数", fontsize=8.8)
    ax = axs[1]
    ax_style(ax, (0, 0.5), (0.5, 1.0), r"发送 $0$：单次与三次多数译码成功的概率", grid=True)
    a = np.linspace(0.01, 0.49, 200)
    ax.plot(a, 1 - a, color=BLUE, lw=2.0, label=r"单次 $1-\alpha$")
    ax.plot(a, (1 - a) ** 2 * (1 + 2 * a), color=RED, lw=2.0, label=r"三次多数 $(1-\alpha)^2(1+2\alpha)$")
    legend(ax, "lower left", 7.8)
    save(fig, "q26.png")


def q27():
    fig, ax = plt.subplots(figsize=(7.4, 4.2), dpi=180)
    ax_style(ax, (1.2, 3.1), (-1.25, 1.25),
             r"$A,B$ 是 $y=\frac{1}{2}$ 与曲线 $y=f(x)$ 的两个交点，$|AB|=\frac{\pi}{6}$；图中标出零点 $\frac{2\pi}{3}$")
    f = lambda x: np.sin(4 * x - 2 * np.pi / 3)
    plot(ax, f, (1.25, 3.05), BLUE, lw=2.0, label=r"$y=f(x)$")
    hline(ax, 0.5, color=RED, ls="--", lw=1.2, label=r"$y=\frac{1}{2}$")
    A = (17 * np.pi / 24, 0.5); B = (21 * np.pi / 24, 0.5)
    pt(ax, A[0], 0.5, "A", color=RED, offset=(-14, 6), fs=8.5)
    pt(ax, B[0], 0.5, "B", color=RED, offset=(4, 6), fs=8.5)
    vline(ax, 2 * np.pi / 3, color=FRAME, lw=0.9, ls=":")
    ax.text(2 * np.pi / 3 + 0.03, -1.12, r"$\frac{2\pi}{3}$", fontsize=8.5, color=MUTED)
    legend(ax, "lower left", 7.6)
    save(fig, "q27.png")


# ---------------- 2022
def q28():
    fig, ax = plt.subplots(figsize=(6.0, 5.0), dpi=180)
    ax_style(ax, (-1.3, 1.3), (-1.25, 1.15), r"球半径 $1$：底面圆半径 $r=\sqrt{1-h^2}$，高为 $h$ 的四棱锥", grid=True)
    ax.set_aspect("equal", adjustable="box")
    ax.add_patch(Circle((0, 0), 1, facecolor="none", edgecolor=BLUE, lw=2.0))
    h = 0.5; r = np.sqrt(1-h*h)
    ax.plot([-r, r], [-h, -h], color=RED, lw=2.0)
    ax.plot([0, 0], [0, -h], color=MID, lw=1.4, ls="--")
    ax.plot([0, 0], [1.02, -1.02], color=FRAME, lw=0.8, ls=":")
    # perspective square base
    th = np.linspace(0, 2*np.pi, 5)
    ax.plot(r*np.cos(th)*0.75, -h + r*np.sin(th)*0.28, color=RED, lw=1.2, ls="--")
    pt(ax, 0, 0, "O（顶点）", color=BLUE, offset=(6, 4), fs=8.6)
    pt(ax, 0, -h, "H", color=MID, offset=(-14, -12), fs=8.6)
    ax.text(0.08, -0.62, r"$h$", fontsize=9.5, color=MID)
    ax.text(-0.95, -0.95, r"$r^2+h^2=1$", fontsize=8.8, color=INK)
    save(fig, "q28.png")


def q29():
    fig, ax = plt.subplots(figsize=(6.2, 4.6), dpi=180)
    ax_style(ax, (-1.25, 1.25), (-2.5, 2.5), r"定义域为 $(-1,1)$ 的奇函数 $f(x)=\ln\frac{1+x}{1-x}$", grid=True)
    plot(ax, lambda x: np.log((1+x)/(1-x)), (-0.98, 0.98), BLUE, lw=2.2, label=r"$f(x)$")
    vline(ax, 1, color=FRAME, lw=1.0, ls="--"); vline(ax, -1, color=FRAME, lw=1.0, ls="--")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-"); vline(ax, 0, color=FRAME, lw=0.8, ls="-")
    pt(ax, 0, 0, "O", color=INK, offset=(-12, -12), fs=8.6)
    legend(ax, "upper left", 8)
    save(fig, "q29.png")


def q30():
    fig, ax = plt.subplots(figsize=(7.4, 4.2), dpi=180)
    ax_style(ax, (0, 11), (-4, 10), r"整数点处 $g(k)$ 与 $f(k)=g(k)-7$ 的取值", grid=False)
    ks = np.arange(1, 9); gv = [6, 4, 6, 8, 6, 4, 6, 8]; fv = [v-7 for v in gv]
    ax.plot(ks, gv, "-o", color=BLUE, lw=1.8, label=r"$g(k)$")
    ax.plot(ks, fv, "-s", color=RED, lw=1.8, label=r"$f(k)=g(k)-7$")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    ax.set_xticks(ks)
    legend(ax, "upper right", 8)
    save(fig, "q30.png")


def q31():
    fig, ax = plt.subplots(figsize=(6.4, 4.3), dpi=180)
    ax_style(ax, (7.6, 11.4), (2.0, 2.5), r"对数函数 $y=\ln x$ 在 $x=8,9,10,11$ 处的取值")
    xx = np.linspace(7.8, 11.2, 300)
    ax.plot(xx, np.log(xx), color=BLUE, lw=2.0, label=r"$y=\ln x$")
    for xv in [8, 9, 10, 11]:
        pt(ax, xv, np.log(xv), f"{xv}", color=RED if xv in (9, 10, 11) else MID, offset=(1, 7), fs=8.2)
    ax.plot([9, 11], [np.log(9), np.log(11)], color=MID, lw=1.2, ls="--")
    ax.scatter([10], [(np.log(9)+np.log(11))/2], color=RED, marker="x", s=50, zorder=9)
    legend(ax, "lower right", 7.8)
    save(fig, "q31.png")


def q32():
    fig, ax = plt.subplots(figsize=(6.4, 4.4), dpi=180)
    ax_style(ax, (-1.55, 2.45), (-0.55, 2.05),
             r"$\angle ADB=120^\circ$，$AD=2$，$CD=2BD$（示意图取 $BD=x$）", grid=False, axes=False)
    x = 1.0
    D = (0.0, 0.0); B = (-x, 0.0); C = (2 * x, 0.0); A = (1.0, np.sqrt(3))
    ax.plot([B[0], C[0]], [0, 0], color=INK, lw=1.8)
    ax.plot([A[0], B[0]], [A[1], B[1]], color=BLUE, lw=1.8)
    ax.plot([A[0], C[0]], [A[1], C[1]], color=BLUE, lw=1.8)
    ax.plot([A[0], D[0]], [A[1], D[1]], color=RED, lw=2.0)
    ax.add_patch(Arc(D, 0.72, 0.72, theta1=60, theta2=180, color=MID, lw=1.0))
    ax.text(-0.48, 0.40, r"$120^\circ$", fontsize=8.5, color=MID)
    for p0, lab, col, off in [(A, "A", INK, (4, 4)), (B, "B", INK, (-14, -6)), (C, "C", INK, (4, -6)), (D, "D", RED, (4, -12))]:
        pt(ax, p0[0], p0[1], lab, color=col, offset=off, fs=9)
    ax.text(-0.52, 0.13, r"$x$", ha="center", fontsize=9, color=MID)
    ax.text(1.0, 0.13, r"$2x$", ha="center", fontsize=9, color=MID)
    ax.text(0.32, 0.82, r"$2$", fontsize=9, color=RED)
    save(fig, "q32.png")


def q33():
    fig, ax = plt.subplots(figsize=(7.0, 4.2), dpi=180)
    ax_style(ax, (1.25, 4.75), (6.0, 23.0),
             r"正四棱锥体积 $V$ 随高 $h$ 变化的图象", grid=True)
    ax.set_xlabel(r"高 $h$", fontsize=9)
    ax.set_ylabel(r"体积 $V$", fontsize=9)
    h = np.linspace(1.5, 4.5, 400)
    ax.plot(h, (2 / 3) * h ** 2 * (6 - h), color=BLUE, lw=2.3)
    ax.axvspan(1.5, 4.5, color=BG1, alpha=0.35, zorder=0)
    ax.set_xticks([1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5])
    save(fig, "q33.png")


def q34():
    fig, ax = plt.subplots(figsize=(7.4, 4.0), dpi=180)
    ax_style(ax, (0, 13), (-3, 3), r"$f(k)$ 周期 $6$：$2,1,-1,-2,-1,1$ 循环；每 $6$ 项和为 $0$", grid=False)
    ks = np.arange(0, 13); vals = [2, 1, -1, -2, -1, 1, 2, 1, -1, -2, -1, 1, 2]
    ax.stem(ks, vals, linefmt="-", markerfmt="o", basefmt="DimGray")
    for k, v in zip(ks, vals[:13]): ax.text(k, v + (0.15 if v >= 0 else -0.32), str(v), ha="center", fontsize=8.3, color=INK)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    ax.set_xticks(ks)
    save(fig, "q34.png")


def q35():
    fig, ax = plt.subplots(figsize=(5.8, 5.0), dpi=180)
    ax_style(ax, (-2.5, 2.5), (-2.5, 2.5), r"椭圆 $x^2+y^2-xy=1$：$-2\leq x+y\leq2$，$\frac{2}{3}\leq x^2+y^2\leq2$", grid=True)
    ax.set_aspect("equal", adjustable="box")
    # rotated ellipse: x=(u+v)/sqrt2? diagonalize: let x=(u+v)/sqrt2,y=(u-v)/sqrt2 -> (u^2/2? compute) x^2+y^2-xy = (1/2)[(u+v)^2+(u-v)^2] - (1/2)(u^2-v^2) = u^2 -v^2/2? Let's just param via matrix
    th = np.linspace(0, 2*np.pi, 500)
    # param from completing square: x=cos t + (1/sqrt3) sin t, y=2/sqrt3 sin t
    x = np.cos(th) + np.sin(th)/np.sqrt(3); y = 2*np.sin(th)/np.sqrt(3)
    ax.plot(x, y, color=BLUE, lw=2.2, label=r"$x^2+y^2-xy=1$")
    for sval, col in [(2, RED), (-2, RED)]: plot(ax, lambda t, sval=sval: sval - t, (-2.1, 2.1), col, lw=1.2, ls="--")
    ax.add_patch(Circle((0, 0), np.sqrt(2), facecolor="none", edgecolor=MID, lw=1.2, ls=":"))
    ax.add_patch(Circle((0, 0), np.sqrt(2/3), facecolor="none", edgecolor=MID, lw=1.2, ls=":"))
    legend(ax, "upper right", 7.4)
    save(fig, "q35.png")


def q36():
    fig, ax = plt.subplots(figsize=(7.4, 4.1), dpi=180)
    ax_style(ax, (1.5, 8.6), (0.1, 0.55), r"取 $p=0.6,q=0.4$：$D_k=p_k-q_k$ 呈“奇偶交替上升”", grid=True)
    p, q = 0.6, 0.4
    vals = []
    import math
    for k in range(2, 9):
        pk = sum(math.comb(k, j)*p**j*q**(k-j) for j in range(k+1) if 2*j-k >= 2)
        qk = sum(math.comb(k, j)*p**j*q**(k-j) for j in range(k+1) if k-2*j >= 2)
        vals.append(pk-qk)
    ks = list(range(2, 9))
    ax.plot(ks, vals, "-", color=MID, lw=1.2)
    ax.scatter([k for k in ks if k % 2 == 0], [v for k, v in zip(ks, vals) if k % 2 == 0], color=BLUE, s=42, zorder=5, label="偶数 $k=2m$")
    ax.scatter([k for k in ks if k % 2 == 1], [v for k, v in zip(ks, vals) if k % 2 == 1], color=RED, s=42, zorder=5, label="奇数 $k=2m+1$")
    for k, v in zip(ks, vals): ax.text(k, v+0.012, f"{v:.3f}", ha="center", fontsize=7.4, color=INK)
    legend(ax, "lower right", 7.8)
    save(fig, "q36.png")


def q37():
    fig, ax = plt.subplots(figsize=(8.8, 3.6), dpi=180)
    ax_style(ax, (0, 1), (0, 1), r"第(2)问：$(2,13)$-可分数列的分组示意", grid=False, axes=False)
    rows = [[1, 4, 7, 10], [3, 6, 9, 12], [5, 8, 11, 14]]
    cols = [BLUE, MID, RED]
    for r, g in enumerate(rows):
        y = 0.70 - r * 0.16
        for j, v in enumerate(g):
            ax.add_patch(Rectangle((0.05 + j * 0.075, y), 0.065, 0.105, facecolor=BG1 if r != 2 else BG2, edgecolor="#C7D2DE", lw=0.8))
            ax.text(0.0825 + j * 0.075, y + 0.052, str(v), ha="center", va="center", fontsize=9.2, color=INK)
        ax.text(0.38, y + 0.052, f"公差 3（第 {r+1} 组）", va="center", fontsize=9.2, color=cols[r])
    ax.text(0.05, 0.14, r"删去第 $2,13$ 项后，剩余下标从 $15$ 起每四个连续整数一组（公差 1）。", fontsize=9.5, color=INK)
    save(fig, "q37.png")


def q38():
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.0), dpi=180)
    t = np.linspace(0.15, 0.95, 300)
    g = 1 - (1 - t) ** 3
    ax = axs[0]
    ax_style(ax, (0, 1), (0, 8.5), r"左：$h(t)=\frac{g(t)}{t^3}$", grid=True)
    ax.plot(t, g / t ** 3, color=BLUE, lw=2.2)
    ax.set_xlabel(r"$t$", fontsize=9); ax.set_ylabel(r"$h(t)$", fontsize=9)
    ax = axs[1]
    ax_style(ax, (0, 1), (0, 3.5), r"右：$k(t)=\frac{g(t)}{t}$", grid=True)
    ax.plot(t, g / t, color=RED, lw=2.2)
    ax.set_xlabel(r"$t$", fontsize=9); ax.set_ylabel(r"$k(t)$", fontsize=9)
    save(fig, "q38.png")


def q39():
    fig, ax = plt.subplots(figsize=(7.6, 3.6), dpi=180)
    ax_style(ax, (0, 1), (0, 1), r"每次投篮后，下一次投篮者的转移概率", grid=False, axes=False)
    rows = [
        ["当前投篮者", "下一次为甲", "下一次为乙"],
        ["甲", "0.6", "0.4"],
        ["乙", "0.2", "0.8"],
    ]
    text_table(ax, rows, [3.0, 2.3, 2.3], header=True, bbox=(0.12, 0.16, 0.88, 0.88), fs=13.0,
               highlight={(1, 1), (2, 2)})
    ax.text(0.5, 0.06, r"甲命中 $0.6$ 留甲、未中 $0.4$ 换乙；乙命中 $0.8$ 留乙、未中 $0.2$ 换甲",
            ha="center", fontsize=8.8, color=MUTED)
    save(fig, "q39.png")


# ---------------- appendix
def a1():
    fig, ax = plt.subplots(figsize=(6.6, 5.2), dpi=180)
    ax_style(ax, (-0.3, 3.5), (-0.3, 3.1),
             r"三棱锥 $P-ABC$ 补成棱长为 $2$ 的正方体（两者外接球相同）", grid=False, axes=False)
    ax.set_aspect("equal", adjustable="box")

    def proj(x, y, z):
        return x + 0.42 * y, z + 0.26 * y

    V = {}
    for x in (0, 2):
        for y in (0, 2):
            for z in (0, 2):
                V[(x, y, z)] = proj(x, y, z)
    edges = []
    for x in (0, 2):
        for y in (0, 2):
            edges.append(((x, y, 0), (x, y, 2)))
    for x in (0, 2):
        for z in (0, 2):
            edges.append(((x, 0, z), (x, 2, z)))
    for y in (0, 2):
        for z in (0, 2):
            edges.append(((0, y, z), (2, y, z)))
    for a, b in edges:
        ax.plot([V[a][0], V[b][0]], [V[a][1], V[b][1]], color=MID, lw=1.0, alpha=0.75)
    P, A, B, C = (0, 0, 0), (2, 0, 0), (0, 2, 0), (0, 0, 2)
    for X, Y, col, ls in [(P, A, RED, "-"), (P, B, RED, "-"), (P, C, RED, "-"),
                           (A, B, BLUE, "-"), (A, C, BLUE, "-"), (B, C, BLUE, "-")]:
        ax.plot([V[X][0], V[Y][0]], [V[X][1], V[Y][1]], color=col, lw=1.9, ls=ls)
    for X, lab, col, off in [(P, "P", INK, (-12, -12)), (A, "A", INK, (4, -12)),
                              (B, "B", INK, (-12, 8)), (C, "C", INK, (5, 8))]:
        pt(ax, V[X][0], V[X][1], lab, color=col, offset=off, fs=9.5)
    save(fig, "a1.png")


def a2():
    fig, ax = plt.subplots(figsize=(6.8, 4.0), dpi=180)
    ax_style(ax, (0, 6.6), (0, 34), r"$a_n=2^n-1$：$1,3,7,15,31,\dots$", grid=True)
    n = np.arange(1, 6); vals = 2**n - 1
    ax.bar(n, vals, color=BLUE, width=0.5, alpha=0.9)
    for k, v in zip(n, vals): ax.text(k, v+0.7, str(v), ha="center", fontsize=9, color=INK)
    ax.set_xticks(n)
    save(fig, "a2.png")


def a3():
    fig, ax = plt.subplots(figsize=(6.8, 4.0), dpi=180)
    ax_style(ax, (0, 6), (0, 0.38), r"$X\sim B(5,0.6)$：分布列在 $k=3$ 处最大", grid=False)
    ks = np.arange(6); import math
    ps = [math.comb(5, k)*0.6**k*0.4**(5-k) for k in ks]
    ax.bar(ks, ps, color=[LIGHT, LIGHT, MID, BLUE, MID, LIGHT], width=0.55)
    for k, p in zip(ks, ps): ax.text(k, p+0.008, f"{p:.3f}", ha="center", fontsize=8.2, color=INK)
    ax.set_xticks(ks)
    save(fig, "a3.png")


def a4():
    fig, ax = plt.subplots(figsize=(7.4, 3.8), dpi=180)
    ax_style(ax, (0, 8), (0, 8), r"按公差 $d$ 分类：$d=1$ 有 $7$ 组，$d=2$ 有 $4$ 组，$d=3$ 有 $1$ 组，共 $12$ 组", grid=False)
    ds = [1, 2, 3]; cnt = [7, 4, 1]
    ax.bar(ds, cnt, color=[BLUE, MID, RED], width=0.5)
    for d, c in zip(ds, cnt): ax.text(d, c+0.15, f"{c} 组", ha="center", fontsize=10, color=INK)
    ax.set_xticks(ds); ax.set_xlabel(r"公差 $d$", fontsize=9)
    save(fig, "a4.png")


FIGS = {name: fn for name, fn in list(globals().items()) if callable(fn) and ((name.startswith("q") and len(name) == 3) or name in ("a1", "a2", "a3", "a4"))}

if __name__ == "__main__":
    todo = sys.argv[1:] if len(sys.argv) > 1 else sorted(FIGS)
    for k in todo:
        FIGS[k](); print("done", k)
