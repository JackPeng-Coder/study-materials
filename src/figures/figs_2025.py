# -*- coding: utf-8 -*-
"""Figures for 2025 questions."""
import numpy as np
from pathlib import Path
from figlib import *

OUT = Path(__file__).resolve().parents[2] / "assets" / "figures"
OUT.mkdir(parents=True, exist_ok=True)


def q07():
    fig, ax = new_fig(width=7.6, height=5.2)
    a, b = 1.0, np.sqrt(7)
    c = np.sqrt(a * a + b * b)
    setup_ax(ax, (-4.2, 4.2), (-4.2, 4.2), title=r"取 $a=1$：$b=\sqrt{7}$，$c=2\sqrt{2}$，$e=2\sqrt{2}$")
    asymptotes(ax, a, b, color=MUTED, lw=1.1)
    plot_hyperbola(ax, a, b, xr=(-4.1, 4.1), yr=(-4.1, 4.1), color=HYP)
    point(ax, -c, 0, r"$F_1(-2\sqrt{2},0)$", color=ACC, offset=(-4, 8), ha="right")
    point(ax, c, 0, r"$F_2$", color=ACC, offset=(4, 8))
    point(ax, -a, 0, r"$A_1$", color=HYP, offset=(-4, -13), ha="right", va="top")
    point(ax, a, 0, r"$A_2$", color=HYP, offset=(4, -13), va="top")
    ax.annotate(r"实轴长 $2a=2$，虚轴长 $2b=2\sqrt{7}$", xy=(-3.9, -3.9), fontsize=8.8, color=INK,
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q07.png")


def q08():
    fig, ax = new_fig(width=8.8, height=5.3)
    setup_ax(ax, (-2.4, 6.0), (-3.2, 5.8), title=r"$C:y^2=6x$，取 $AB$ 斜率 $k=2$ 的一般位置")
    plot_parabola(ax, 3, "right", trange=(-1.85, 1.95), color=PAR)
    F = np.array([1.5, 0.0]); P0 = np.array([-1.5, 0.0])
    k = 2.0
    A = np.array([(18 + 6 * np.sqrt(5)) / 8, 0.0]); A[1] = k * (A[0] - 1.5)
    B = np.array([(18 - 6 * np.sqrt(5)) / 8, 0.0]); B[1] = k * (B[0] - 1.5)
    D = np.array([-1.5, A[1]]); E = np.array([-1.5, 3.0 / k])
    plot_line(ax, P0, (2.5, 7.5), color=MUTED, lw=1.4, ls="-")
    ax.plot([-1.5, -1.5], [-3.1, 5.7], color=HYP, lw=1.3, ls=(0, (5, 3)))
    dashed_seg(ax, A, D, color=ACC, lw=1.5)
    dashed_seg(ax, A, F, color=ACC, lw=1.2)
    plot_line(ax, F, E, color=PURPLE, lw=1.3)
    dashed_seg(ax, A, E, color=GREEN, lw=1.2, ls="--")
    dashed_seg(ax, B, E, color=GREEN, lw=1.2, ls="--")
    point(ax, *F, r"$F$", color=ACC, offset=(5, -12), va="top")
    point(ax, *A, r"$A$", color=INK, offset=(5, 2))
    point(ax, *B, r"$B$", color=INK, offset=(5, -8), va="top")
    point(ax, *D, r"$D$", color=ACC, offset=(-5, 2), ha="right")
    point(ax, *E, r"$E$", color=PURPLE, offset=(-5, -8), ha="right", va="top")
    ax.annotate(r"$l:x=-\frac{3}{2}$", xy=(-1.5, 5.5), xytext=(-2.3, 5.3), fontsize=9, color=HYP)
    ax.annotate(r"$AD=AF$", xy=(2.4, 4.5), fontsize=9, color=ACC)
    ax.annotate(r"$AB:y=2(x-\frac{3}{2})$", xy=(3.9, 5.1), fontsize=8.8, color=MUTED)
    save(fig, OUT / "q08.png")


def q09():
    fig, axes = new_fig(ncols=2, width=10.2, height=5.6, wspace=0.12)
    # left: part 1
    ax = setup_ax(axes[0], (-3.7, 3.7), (-2.0, 2.0), title=r"(1) 椭圆与 $|AB|=\sqrt{10}$")
    plot_ellipse(ax, 3, 1, color=ELL)
    A = np.array([0.0, -1.0]); B = np.array([3.0, 0.0])
    plot_line(ax, A, B, color=ACC, lw=1.5, ls="-")
    point(ax, *A, r"$A(0,-1)$", color=ACC, offset=(-4, -11), ha="right", va="top")
    point(ax, *B, r"$B(3,0)$", color=ACC, offset=(4, 6))
    ax.annotate(r"$|AB|=\sqrt{10}$", xy=(1.8, -0.62), fontsize=9.8, color=ACC,
                bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.85))
    ax.annotate(r"$C:\frac{x^2}{9}+y^2=1$", xy=(-3.4, 1.62), fontsize=9.2, color=INK)
    # right: part 2
    ax = setup_ax(axes[1], (-4.7, 4.2), (-8.9, 1.9), title=r"(2) ② 圆 $C_0$、圆 $O_R$ 与椭圆上的 $Q$")
    plot_ellipse(ax, 3, 1, color=ELL)
    t = np.linspace(0, 2 * np.pi, 500)
    ax.plot(np.sqrt(2) * np.cos(t), np.sqrt(2) * np.sin(t), color=CYAN, lw=1.8, ls="--")
    C0 = np.array([0.0, -4.0]); rP = 3 * np.sqrt(2)
    ax.plot(rP * np.cos(t), C0[1] + rP * np.sin(t), color=HYP, lw=2.0)
    Q = np.array([3 * np.sqrt(3) / 2, 0.5])
    P = C0 - rP * (Q - C0) / np.linalg.norm(Q - C0)
    # R on ray A-P with AP*AR=3
    A = np.array([0.0, -1.0]); lam = 3.0 / np.sum((P - A) ** 2)
    R = A + lam * (P - A)
    plot_line(ax, A, P, color=ACC, lw=1.3, ls="-")
    dashed_seg(ax, O := np.array([0.0, 0.0]), Q, color=MUTED, lw=1.0)
    dashed_seg(ax, C0, Q, color=HYP, lw=1.3, ls="--")
    point(ax, *C0, r"$C_0(0,-4)$", color=HYP, offset=(6, 2))
    point(ax, *Q, r"$Q$", color=INK, offset=(5, 3))
    point(ax, *P, r"$P$", color=HYP, offset=(-5, -5), ha="right", va="top")
    point(ax, *R, r"$R$", color=CYAN, offset=(-5, -7), ha="right", va="top")
    point(ax, *A, r"$A$", color=ACC, offset=(-5, 2), ha="right")
    ax.annotate(r"$O_R:x^2+y^2=2$", xy=(-4.4, 1.15), fontsize=8.5, color=CYAN)
    ax.annotate(r"$|PQ|_{\max}=3\sqrt{3}+3\sqrt{2}$", xy=(-4.3, -8.55), fontsize=8.7, color=INK,
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q09.png")


def q10():
    fig, ax = new_fig(width=8.6, height=5.0)
    setup_ax(ax, (-2.2, 5.6), (-1.4, 5.3), title=r"由 $BF$ 确定 $F,B$，再取 $A$ 使 $AB\perp$ 准线")
    plot_parabola(ax, 2, "right", trange=(-1.2, 2.5), color=PAR)
    F = np.array([1.0, 0.0]); B = np.array([-1.0, 4.0]); A = np.array([4.0, 4.0])
    ax.plot([-1, -1], [-1.3, 5.2], color=HYP, lw=1.3, ls=(0, (5, 3)))
    plot_line(ax, B, F, color=MUTED, lw=1.4)
    ax.plot([-1, 4], [4, 4], color=ACC, lw=1.8)
    dashed_seg(ax, A, F, color=GREEN, lw=1.6, ls="--")
    point(ax, *F, r"$F(1,0)$", color=ACC, offset=(5, 6))
    point(ax, *B, r"$B(-1,4)$", color=HYP, offset=(-5, 3), ha="right")
    point(ax, *A, r"$A(4,4)$", color=ACC, offset=(5, 4))
    ax.annotate(r"$|AF|=|AB|=5$", xy=(1.5, 4.35), fontsize=10, color=ACC, ha="center")
    ax.annotate(r"$x=-1$", xy=(-1.0, -1.0), xytext=(-2.1, -0.85), fontsize=9, color=HYP)
    ax.annotate(r"$y=-2x+2$", xy=(2.2, 0.35), fontsize=8.8, color=MUTED)
    save(fig, OUT / "q10.png")


def q11():
    fig, ax = new_fig(width=7.8, height=5.8)
    a = 1.0; b = 2 * np.sqrt(3); c = np.sqrt(13)
    setup_ax(ax, (-4.6, 4.6), (-4.5, 4.5), title=r"取 $a=1,\ b=2\sqrt{3}$：圆 $x^2+y^2=13$ 与渐近线交于 $M,N$")
    t = np.linspace(0, 2 * np.pi, 600)
    ax.plot(c * np.cos(t), c * np.sin(t), color=PURPLE, lw=1.6, ls="--")
    asymptotes(ax, a, b, color=MUTED, lw=1.0)
    plot_hyperbola(ax, a, b, xr=(-4.5, 4.5), yr=(-4.4, 4.4), color=HYP)
    A1 = np.array([-1.0, 0.0]); A2 = np.array([1.0, 0.0])
    M = np.array([1.0, 2 * np.sqrt(3)]); N = np.array([-1.0, -2 * np.sqrt(3)])
    shade_poly(ax, [N, A1, M, A2], color=FILL_TEAL, alpha=0.55)
    for P, Q in [(N, A1), (A1, M), (M, A2), (A2, N)]:
        ax.plot([P[0], Q[0]], [P[1], Q[1]], color=GREEN, lw=1.5)
    angle_arc(ax, A1, N, M, radius=0.55, color=ACC, lw=1.4, label=r"$150^\circ$", label_offset=0.48, label_fs=8.8)
    angle_arc(ax, M, A1, A2, radius=0.45, color=ACC, lw=1.2, label=r"$30^\circ$", label_offset=0.38, label_fs=8.5)
    point(ax, *A1, r"$A_1$", color=INK, offset=(-5, -10), ha="right", va="top")
    point(ax, *A2, r"$A_2$", color=INK, offset=(5, -10), va="top")
    point(ax, *M, r"$M(a,b)$", color=INK, offset=(6, 2))
    point(ax, *N, r"$N(-a,-b)$", color=INK, offset=(-5, -6), ha="right", va="top")
    point(ax, -c, 0, r"$F_1$", color=ACC, offset=(-4, 7), ha="right")
    point(ax, c, 0, r"$F_2$", color=ACC, offset=(4, 7))
    ax.annotate(r"圆：$x^2+y^2=c^2$", xy=(-4.4, 4.0), fontsize=8.7, color=PURPLE)
    ax.annotate(r"$S_{NA_1MA_2}=2ab=8\sqrt{3}$", xy=(-4.4, -4.15), fontsize=8.7, color=INK,
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q11.png")


def q12():
    fig, ax = new_fig(width=7.8, height=5.4)
    setup_ax(ax, (-2.5, 2.5), (-2.35, 1.75), title=r"椭圆 $\frac{x^2}{4}+\frac{y^2}{2}=1$ 与过 $P_0(0,-2)$ 的两条对称直线")
    plot_ellipse(ax, 2, np.sqrt(2), color=ELL)
    P0 = np.array([0.0, -2.0])
    k = np.sqrt(6) / 2
    xA = (np.sqrt(6) + np.sqrt(2)) / 2; xB = (np.sqrt(6) - np.sqrt(2)) / 2
    A = np.array([xA, k * xA - 2]); B = np.array([xB, k * xB - 2])
    shade_poly(ax, [O := np.array([0.0, 0.0]), A, B], color=FILL_AMBER, alpha=0.75)
    plot_line(ax, P0, A, color=ACC, lw=1.8)
    plot_line(ax, P0, (-xA, k * xA - 2), color=MUTED, lw=1.2, ls="--")
    dashed_seg(ax, O, A, color=GREEN, lw=1.1, ls="--")
    dashed_seg(ax, O, B, color=GREEN, lw=1.1, ls="--")
    point(ax, *P0, r"$P_0(0,-2)$", color=ACC, offset=(5, -6), va="top")
    point(ax, *A, r"$A$", color=INK, offset=(5, 2))
    point(ax, *B, r"$B$", color=INK, offset=(-5, -6), ha="right", va="top")
    ax.annotate(r"$y=\frac{\sqrt{6}}{2}x-2$", xy=(1.25, 0.95), fontsize=8.8, color=ACC, rotation=39)
    ax.annotate(r"$S_{\triangle OAB}=\sqrt{2},\quad |AB|=\sqrt{5}$", xy=(-0.05, 1.42), fontsize=9.2, color=INK, ha="center",
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q12.png")


if __name__ == "__main__":
    q07(); q08(); q09(); q10(); q11(); q12()
    print("2025 figures done")
