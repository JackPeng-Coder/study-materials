# -*- coding: utf-8 -*-
"""Figures for 2026 questions."""
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from figlib import *

OUT = Path(__file__).resolve().parents[2] / "assets" / "figures"
OUT.mkdir(parents=True, exist_ok=True)


def q01():
    fig, ax = new_fig(width=8.6, height=5.2)
    setup_ax(ax, (-2.2, 11.0), (-2.0, 10.2), title="两抛物线均过点 $(4,8)$，焦点距离 $|F_1F_2|=\\frac{\\sqrt{65}}{2}$")
    # C1: y^2=16x (p1=8), C2: x^2=2y (p2=1)
    plot_parabola(ax, 8, "right", trange=(-1.25, 1.55), color=PAR, label="$C_1:y^2=16x$")
    plot_parabola(ax, 1, "up", trange=(-4.6, 4.6), color=HYP, label="$C_2:x^2=2y$")
    point(ax, 4, 8, "$(4,8)$", color=INK, offset=(7, 4))
    point(ax, 4, 0, "$F_1(4,0)$", color=PAR, offset=(6, -14), va="top")
    point(ax, 0, 0.5, "$F_2\\left(0,\\frac{1}{2}\\right)$", color=HYP, offset=(7, 5))
    dashed_seg(ax, (0, 0.5), (4, 0), color=ACC, lw=1.7, ls="-")
    ax.annotate("$\\frac{\\sqrt{65}}{2}$", xy=(2, 0.25), xytext=(2.5, 1.15), fontsize=10, color=ACC,
                ha="left", bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.85))
    dashed_seg(ax, (4, 8), (4, 0), color=MUTED, lw=1.0)
    dashed_seg(ax, (4, 8), (0, 0.5), color=MUTED, lw=1.0)
    ax.plot([0, 0], [-0.3, 0.5], color=MUTED, lw=1.0)
    legend_line(ax, PAR, "$C_1:y^2=16x$", loc="upper left", extra=[Line2D([0], [0], color=HYP, lw=2, label="$C_2:x^2=2y$")])
    save(fig, OUT / "q01.png")


def q02():
    fig, ax = new_fig(width=7.4, height=5.2)
    a = 1 / np.sqrt(5); b = 1 / np.sqrt(6); c = np.sqrt(11 / 30)
    setup_ax(ax, (-1.38, 1.38), (-1.18, 1.18), title="$5x^2-6y^2=1$：$e=\\frac{c}{a}=\\frac{\\sqrt{66}}{6}$")
    asymptotes(ax, a, b, color=MUTED, lw=1.1)
    plot_hyperbola(ax, a, b, xr=(-1.36, 1.36), yr=(-1.16, 1.16), color=HYP)
    point(ax, -a, 0, "$A_1(-a,0)$", color=HYP, offset=(-6, -14), ha="right", va="top")
    point(ax, a, 0, "$A_2(a,0)$", color=HYP, offset=(6, -14), va="top")
    point(ax, -c, 0, "$F_1$", color=ACC, offset=(-5, 7), ha="right")
    point(ax, c, 0, "$F_2$", color=ACC, offset=(5, 7))
    ax.annotate("渐近线 $y=\\pm\\sqrt{\\frac{5}{6}}x$", xy=(0.0, -0.78), fontsize=9.2, color=MUTED, ha="center", bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="none", alpha=0.9))
    ax.annotate("$a^2=\\frac{1}{5},\\ b^2=\\frac{1}{6},\\ c^2=\\frac{11}{30}$", xy=(0.0, -1.02), fontsize=9.5, color=INK,
                ha="center", bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q02.png")


def q03():
    fig, axes = new_fig(ncols=2, width=10.2, height=5.0, wspace=0.14)
    a, b = 2.0, np.sqrt(3)
    F = np.array([-1.0, 0.0])
    # panel a: k=sqrt5/2
    ax = setup_ax(axes[0], (-2.75, 2.75), (-2.35, 2.35), title="（i）$k=\\frac{\\sqrt{5}}{2}$：$S_{\\triangle PQR}=3S_{\\triangle PFO}$")
    plot_ellipse(ax, a, b, color=ELL)
    k = np.sqrt(5) / 2
    P = np.array([0.5, 3 * np.sqrt(5) / 4]); Q = np.array([-7 / 4, -3 * np.sqrt(5) / 8]); R = -P
    shade_poly(ax, [P, Q, R], color=FILL_ROSE, alpha=0.55)
    plot_line(ax, P, Q, color=ACC, lw=1.6)
    dashed_seg(ax, P, R, color=MUTED, lw=1.2)
    dashed_seg(ax, P, F, color=HYP if False else PURPLE, lw=1.2)
    dashed_seg(ax, F, Q, color=ACC, lw=1.2)
    point(ax, *F, "$F(-1,0)$", color=ACC, offset=(-5, 8), ha="right")
    point(ax, 0, 0, "$O$", color=INK, offset=(-7, -10), ha="right", va="top")
    point(ax, *P, "$P$", color=INK, offset=(6, 4))
    point(ax, *Q, "$Q$", color=INK, offset=(-7, -8), ha="right", va="top")
    point(ax, *R, "$R$", color=INK, offset=(-6, -10), ha="right", va="top")
    # panel b: k=sqrt3/2
    ax = setup_ax(axes[1], (-2.75, 2.75), (-2.35, 2.35), title="（ii）$k=\\frac{\\sqrt{3}}{2}$：$\\tan\\angle PQR$ 取最小值")
    plot_ellipse(ax, a, b, color=ELL)
    k2 = np.sqrt(3) / 2
    xp = (-1 + np.sqrt(7)) / 2; xq = (-1 - np.sqrt(7)) / 2
    P2 = np.array([xp, k2 * (xp + 1)]); Q2 = np.array([xq, k2 * (xq + 1)]); R2 = -P2
    shade_poly(ax, [P2, Q2, R2], color=FILL_TEAL, alpha=0.55)
    plot_line(ax, P2, Q2, color=ACC, lw=1.6)
    dashed_seg(ax, P2, R2, color=MUTED, lw=1.2)
    dashed_seg(ax, Q2, R2, color=HYP, lw=1.5)
    point(ax, *F, "$F$", color=ACC, offset=(-5, 8), ha="right")
    point(ax, 0, 0, "$O$", color=INK, offset=(-7, -10), ha="right", va="top")
    point(ax, *P2, "$P$", color=INK, offset=(6, 4))
    point(ax, *Q2, "$Q$", color=INK, offset=(-6, -9), ha="right", va="top")
    point(ax, *R2, "$R$", color=INK, offset=(-6, -10), ha="right", va="top")
    angle_arc(ax, Q2, P2, R2, radius=0.56, color=ACC, lw=1.3, label="$\\theta$", label_offset=0.26, label_fs=10)
    ax.annotate("$\\tan\\angle PQR=4k+\\frac{3}{k}\\geqslant 4\\sqrt{3}$", xy=(-2.55, -2.12), fontsize=9, color=INK,
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q03.png")


def q04():
    fig, ax = new_fig(width=8.4, height=5.2)
    setup_ax(ax, (-3.2, 4.0), (-4.4, 4.4), title="$x^2-\\frac{y^2}{12}=1$：渐近线 $y=\\pm2\\sqrt{3}x$")
    asymptotes(ax, 1, 2 * np.sqrt(3), color=MUTED, lw=1.1)
    plot_hyperbola(ax, 1, 2 * np.sqrt(3), xr=(-3.3, 4.1), yr=(-4.5, 4.5), color=HYP)
    point(ax, 1, 0, "$(1,0)$", color=INK, offset=(5, -14), va="top")
    point(ax, -1, 0, "$(-1,0)$", color=HYP, offset=(-5, -14), ha="right", va="top")
    point(ax, np.sqrt(7) / 2, 3, "$\\left(\\frac{\\sqrt{7}}{2},3\\right)$", color=ACC, offset=(6, 3))
    ax.annotate("$a=1,\\ b=2\\sqrt{3}$", xy=(-3.05, -4.15), fontsize=9.5, color=INK,
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#E5E7EB", alpha=0.95))
    ax.annotate("$y=2\\sqrt{3}x$", xy=(1.9, 3.7), fontsize=8.8, color=MUTED)
    ax.annotate("$y=-2\\sqrt{3}x$", xy=(1.3, -4.25), fontsize=8.8, color=MUTED)
    save(fig, OUT / "q04.png")


def q05():
    fig, axes = new_fig(ncols=2, width=10.2, height=4.9, wspace=0.17)
    # panel C: tangent
    ax = setup_ax(axes[0], (-2.0, 5.4), (-1.6, 5.6), title="判断 C：$k=\\sqrt{2}$ 时相切")
    plot_parabola(ax, 4, "right", trange=(-1.5, 1.85), color=PAR)
    P0 = np.array([-1.0, 0.0]); B = np.array([1.0, 2 * np.sqrt(2)]); F = np.array([2.0, 0.0])
    plot_line(ax, P0, B, color=ACC, lw=1.6)
    plot_line(ax, B, F, color=HYP, lw=1.4, ls="--")
    point(ax, *B, "$B(1,2\\sqrt{2})$", color=INK, offset=(6, 2))
    point(ax, *F, "$F(2,0)$", color=HYP, offset=(5, -13), va="top")
    point(ax, *P0, "$(-1,0)$", color=ACC, offset=(-4, -13), ha="right", va="top")
    ax.annotate("$l:y=\\sqrt{2}(x+1)$", xy=(2.6, 4.95), fontsize=9, color=ACC)
    ax.annotate("$k_{BF}=-2\\sqrt{2}$，夹角正切为 $\\sqrt{2}\\ne\\sqrt{3}$", xy=(-1.85, 5.15), fontsize=8.6, color=INK,
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#E5E7EB", alpha=0.95))
    # panel D: k=2 minimum triangle
    ax = setup_ax(axes[1], (-1.9, 3.1), (-1.2, 5.2), title="判断 D：$k=2$ 时面积最小")
    plot_parabola(ax, 4, "right", trange=(-1.65, 2.35), color=PAR)
    plot_line(ax, P0, (1.4, 4.8), color=ACC, lw=1.6)
    A = np.array([0.5, 2.0]); H = np.array([0.1, 2.2])
    s = 2 / np.sqrt(15); u = np.array([1, 2]) / np.sqrt(5)
    Bc = H - (s / 2) * u; Cc = H + (s / 2) * u
    shade_poly(ax, [A, Bc, Cc], color=FILL_AMBER, alpha=0.9)
    ax.plot([A[0], H[0]], [A[1], H[1]], color=HYP, lw=1.4, ls="--")
    ax.plot([Bc[0], A[0], Cc[0]], [Bc[1], A[1], Cc[1]], color=ACC, lw=1.5)
    right_angle(ax, H, A, Cc, size=0.16, color=HYP)
    point(ax, *A, "$A$", color=INK, offset=(6, 2))
    point(ax, *H, "$H$", color=HYP, offset=(5, -10), va="top")
    point(ax, *P0, "$(-1,0)$", color=ACC, offset=(-4, -12), ha="right", va="top")
    ax.annotate("$2x-y+2=0$", xy=(0.75, 4.25), fontsize=9, color=ACC)
    ax.annotate("$d_{\\min}=\\frac{1}{\\sqrt{5}}$\n$S_{\\min}=\\frac{d_{\\min}^2}{\\sqrt{3}}=\\frac{\\sqrt{3}}{15}$", xy=(-1.75, 4.55),
                fontsize=8.8, color=INK, va="top",
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q05.png")


def q06():
    fig, axes = new_fig(ncols=2, nrows=2, width=9.6, height=8.6, wspace=0.14, hspace=0.28)
    # (a) part 1
    ax = setup_ax(axes[0, 0], (-2.0, 2.0), (-1.55, 1.55), title="(a) 第(1)问：通径长 $\\sqrt{2}$")
    plot_ellipse(ax, np.sqrt(2), 1.0, color=ELL)
    point(ax, 1, 0, "$F(1,0)$", color=ACC, offset=(5, 7))
    dashed_seg(ax, (1, -np.sqrt(2) / 2), (1, np.sqrt(2) / 2), color=HYP, lw=2.0, ls="-")
    point(ax, 1, np.sqrt(2) / 2, "$\\left(1,\\frac{\\sqrt{2}}{2}\\right)$", color=HYP, offset=(5, 2), fs=9)
    point(ax, 1, -np.sqrt(2) / 2, "$\\left(1,-\\frac{\\sqrt{2}}{2}\\right)$", color=HYP, offset=(5, -4), va="top", fs=9)
    ax.annotate("$E:\\frac{x^2}{2}+y^2=1,\\ e=\\frac{\\sqrt{2}}{2}$", xy=(0.0, -1.38), fontsize=9.2, color=INK, ha="center",
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#E5E7EB", alpha=0.95))
    # (b) t=2 ellipse
    ax = setup_ax(axes[0, 1], (-5.6, 2.0), (-2.25, 2.25), title="(b) $t=2$：$M'$ 为椭圆")
    plot_ellipse(ax, 2 * np.sqrt(2), np.sqrt(2), cx=-2, color=ELL)
    point(ax, -2, 0, "$C_0(-2,0)$", color=HYP, offset=(-3, 8), ha="center")
    for xx in [-2 - 2 * np.sqrt(2), -2 + 2 * np.sqrt(2)]:
        point(ax, xx, 0, None, color=ELL, marker="o", size=26, edge=INK)
        ax.scatter([xx], [0], s=55, facecolors="white", edgecolors=ELL, zorder=9, linewidths=1.4)
    point(ax, 0, 0, "$O$", color=INK, offset=(-6, -10), ha="right", va="top")
    ax.annotate("$\\frac{(x+2)^2}{8}+\\frac{y^2}{2}=1$\n（去掉 $x$ 轴两顶点）", xy=(0.2, -2.02), fontsize=8.8, color=INK, ha="center",
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#E5E7EB", alpha=0.95))
    # (c) t=1 hyperbola
    ax = setup_ax(axes[1, 0], (-1.8, 5.8), (-3.0, 3.0), title="(c) $t=1$：$M'$ 为双曲线")
    asymptotes(ax, np.sqrt(2), 1.0, cx=2, color=MUTED, lw=1.0)
    plot_hyperbola(ax, np.sqrt(2), 1.0, cx=2, color=HYP, xr=(-1.85, 5.85), yr=(-3.05, 3.05))
    point(ax, 2, 0, "$C_0(2,0)$", color=HYP, offset=(0, 9), ha="center")
    for xx in [2 - np.sqrt(2), 2 + np.sqrt(2)]:
        point(ax, xx, 0, None, color=HYP, marker="o", size=26, edge=INK)
        ax.scatter([xx], [0], s=55, facecolors="white", edgecolors=HYP, zorder=9, linewidths=1.4)
    point(ax, 0, 0, "$O$", color=INK, offset=(-6, -10), ha="right", va="top")
    ax.annotate("$\\frac{(x-2)^2}{2}-y^2=1$\n（去掉两实顶点）", xy=(2.0, -2.72), fontsize=8.8, color=INK, ha="center",
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#E5E7EB", alpha=0.95))
    # (d) t=sqrt2 parabola
    ax = setup_ax(axes[1, 1], (-3.9, 2.2), (-2.7, 2.7), title="(d) $t=\\sqrt{2}$：$M'$ 为抛物线（无中心）")
    plot_parabola(ax, 4, "left", vertex=(1 / np.sqrt(2), 0), trange=(-2.4, 2.4), color=PAR)
    point(ax, 1 / np.sqrt(2), 0, None, color=PAR, marker="o", size=30)
    ax.scatter([1 / np.sqrt(2)], [0], s=65, facecolors="white", edgecolors=PAR, zorder=9, linewidths=1.5)
    point(ax, 0, 0, "$O$", color=INK, offset=(-6, -10), ha="right", va="top")
    ax.annotate("$y^2=1-\\sqrt{2}x$\n（去掉顶点）", xy=(-0.2, -2.48), fontsize=8.8, color=INK, ha="center",
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q06.png")


if __name__ == "__main__":
    q01(); q02(); q03(); q04(); q05(); q06()
    print("2026 figures done")

