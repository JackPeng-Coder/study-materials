# -*- coding: utf-8 -*-
"""Figures for 2023 questions."""
import numpy as np
from pathlib import Path
from figlib import *

OUT = Path(__file__).resolve().parents[2] / "assets" / "figures"
OUT.mkdir(parents=True, exist_ok=True)


def q20():
    fig, ax = new_fig(width=8.2, height=4.8)
    setup_ax(ax, (-2.45, 2.45), (-1.55, 1.55), title=r"$C_1:\frac{x^2}{4/3}+y^2=1$ 与 $C_2:\frac{x^2}{4}+y^2=1$")
    plot_ellipse(ax, 2 / np.sqrt(3), 1, color=HYP, label=r"$C_1$")
    plot_ellipse(ax, 2.0, 1.0, color=ELL, label=r"$C_2$")
    c1 = np.sqrt(1 / 3); c2 = np.sqrt(3)
    point(ax, -c1, 0, None, color=HYP, size=20); point(ax, c1, 0, None, color=HYP, size=20)
    point(ax, -c2, 0, None, color=ELL, size=20); point(ax, c2, 0, None, color=ELL, size=20)
    point(ax, 0, 1, r"上顶点 $(0,1)$", color=INK, offset=(4, 4), fs=9)
    ax.annotate(r"$e_1=\frac{1}{2},\ a_1=\frac{2\sqrt{3}}{3}$", xy=(-2.3, 1.25), fontsize=9.2, color=HYP,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.9))
    ax.annotate(r"$e_2=\frac{\sqrt{3}}{2},\ a_2=2$", xy=(0.45, 1.22), fontsize=9.2, color=ELL,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.9))
    save(fig, OUT / "q20.png")


def q21():
    fig, ax = new_fig(width=8.4, height=5.2)
    a, b, c = np.sqrt(5), 2.0, 3.0
    setup_ax(ax, (-5.2, 7.4), (-5.6, 7.0), title=r"$C:\frac{x^2}{5}-\frac{y^2}{4}=1$，取 $c=3$：$A(5,-4)$，$B(0,6)$")
    asymptotes(ax, a, b, color=MUTED, lw=1.0)
    plot_hyperbola(ax, a, b, xr=(-5.0, 7.2), yr=(-5.5, 6.8), color=HYP)
    F1 = np.array([-c, 0.0]); F2 = np.array([c, 0.0]); A = np.array([5.0, -4.0]); B = np.array([0.0, 6.0])
    ax.plot([-3, 5], [0, -4], color=GREEN, lw=1.5)
    ax.plot([-3, 0], [0, 6], color=ACC, lw=1.5)
    ax.plot([3, 5], [0, -4], color=GREEN, lw=1.5, ls="--")
    ax.plot([3, 0], [0, 6], color=ACC, lw=1.5, ls="--")
    right_angle(ax, F1, A, B, size=0.5, color=PURPLE)
    point(ax, *F1, r"$F_1(-3,0)$", color=ACC, offset=(-5, -9), ha="right", va="top")
    point(ax, *F2, r"$F_2(3,0)$", color=ACC, offset=(5, -9), va="top")
    point(ax, *A, r"$A(5,-4)$", color=GREEN, offset=(5, -4), va="top")
    point(ax, *B, r"$B(0,6)$", color=ACC, offset=(5, 3))
    ax.annotate(r"$|AF_1|=\frac{4\sqrt{5}}{3}c,\ |AF_2|=\frac{2\sqrt{5}}{3}c$", xy=(-5.0, 6.35), fontsize=8.6, color=INK,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q21.png")


def q22():
    fig, ax = new_fig(width=7.4, height=5.6)
    setup_ax(ax, (-2.1, 2.1), (-0.55, 2.85), title=r"$W:y=x^2+\frac{1}{4}$ 上的三个顶点 $A,B,C$ 构成矩形（$D\notin W$）")
    xs = np.linspace(-1.55, 1.55, 400)
    ax.plot(xs, xs ** 2 + 0.25, color=PAR, lw=2.3)
    ax.axhline(0, color=HYP, lw=1.2, ls=(0, (5, 3)))
    ax.annotate(r"准线 $y=0$（$x$ 轴）", xy=(-2.0, 0.08), fontsize=8.5, color=HYP)
    A = np.array([1.0, 1.25]); B = np.array([0.0, 0.25]); C = np.array([-1.0, 1.25]); D = np.array([0.0, 2.25])
    shade_poly(ax, [A, B, C, D], color=FILL_TEAL, alpha=0.5)
    for P, Q in [(A, B), (B, C), (C, D), (D, A)]:
        ax.plot([P[0], Q[0]], [P[1], Q[1]], color=GREEN, lw=1.6)
    right_angle(ax, B, A, C, size=0.18, color=GREEN)
    point(ax, 0, 0.5, r"焦点 $F\left(0,\frac{1}{2}\right)$", color=ACC, offset=(5, 2), fs=8.8)
    point(ax, *A, "$A$", color=INK, offset=(5, 2))
    point(ax, *B, "$B$", color=INK, offset=(-5, -10), ha="right", va="top")
    point(ax, *C, "$C$", color=INK, offset=(-5, 2), ha="right")
    point(ax, *D, "$D$", color=MUTED, offset=(5, 2))
    ax.annotate(r"$AB=BC=\sqrt{2}$，周长 $4\sqrt{2}>3\sqrt{3}$", xy=(-2.0, 2.62), fontsize=8.7, color=INK,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q22.png")


def q23():
    fig, ax = new_fig(width=7.6, height=5.2)
    setup_ax(ax, (-2.6, 2.6), (-1.9, 1.9), title=r"$C:\frac{x^2}{3}+y^2=1$，$l:y=x-\frac{\sqrt{2}}{3}$")
    plot_ellipse(ax, np.sqrt(3), 1.0, color=ELL)
    F1 = np.array([-np.sqrt(2), 0.0]); F2 = np.array([np.sqrt(2), 0.0]); M = np.array([np.sqrt(2) / 3, 0.0])
    m = -np.sqrt(2) / 3
    x1 = (3 * np.sqrt(2) + np.sqrt(102)) / 12; x2 = (3 * np.sqrt(2) - np.sqrt(102)) / 12
    A = np.array([x1, x1 + m]); B = np.array([x2, x2 + m])
    plot_line(ax, A, B, color=ACC, lw=1.6)
    dashed_seg(ax, F1, F2, color=MUTED, lw=0.9)
    point(ax, *F1, "$F_1$", color=ACC, offset=(-4, 8), ha="right")
    point(ax, *F2, "$F_2$", color=ACC, offset=(4, 8))
    point(ax, *M, r"$M\left(\frac{\sqrt{2}}{3},0\right)$", color=PURPLE, offset=(4, -11), va="top", fs=9)
    point(ax, *A, "$A$", color=INK, offset=(5, 3))
    point(ax, *B, "$B$", color=INK, offset=(-5, -6), ha="right", va="top")
    ax.annotate(r"$F_1M:MF_2=2:1$", xy=(0.32, 0.95), fontsize=9, color=PURPLE)
    save(fig, OUT / "q23.png")


def q24():
    fig, ax = new_fig(width=8.6, height=5.2)
    setup_ax(ax, (-2.3, 6.2), (-4.4, 3.6), title=r"$C:y^2=4x$ 的焦点弦 $MN$，以 $MN$ 为直径的圆与准线 $x=-1$ 相切")
    plot_parabola(ax, 2, "right", trange=(-1.9, 2.0), color=PAR)
    ax.plot([-1, -1], [-4.3, 3.5], color=HYP, lw=1.3, ls=(0, (5, 3)))
    M = np.array([3.0, -2 * np.sqrt(3)]); N = np.array([1 / 3, 2 * np.sqrt(3) / 3]); F = np.array([1.0, 0.0])
    C = (M + N) / 2; R = np.linalg.norm(M - N) / 2
    th = np.linspace(0, 2 * np.pi, 500)
    ax.plot(C[0] + R * np.cos(th), C[1] + R * np.sin(th), color=PURPLE, lw=1.5, ls="--")
    plot_line(ax, M, N, color=ACC, lw=1.6)
    T = np.array([-1.0, C[1]])
    dashed_seg(ax, C, T, color=PURPLE, lw=1.2)
    point(ax, *M, r"$M(3,-2\sqrt{3})$", color=INK, offset=(5, -5), va="top")
    point(ax, *N, r"$N\left(\frac{1}{3},\frac{2\sqrt{3}}{3}\right)$", color=INK, offset=(4, 4), fs=9)
    point(ax, *F, "$F$", color=ACC, offset=(4, -10), va="top")
    point(ax, *C, None, color=PURPLE, offset=(0, 0))
    point(ax, *T, None, color=HYP, size=24)
    point(ax, 0, 0, "$O$", color=INK, offset=(-4, -10), ha="right", va="top")
    ax.annotate(r"圆心到准线距离 $=\frac{8}{3}=R$", xy=(2.4, 2.8), fontsize=8.7, color=PURPLE,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.9))
    save(fig, OUT / "q24.png")


def q25():
    fig, ax = new_fig(width=7.4, height=6.0)
    setup_ax(ax, (-6.6, 3.2), (-7.6, 7.6), title=r"$C:\frac{x^2}{4}-\frac{y^2}{16}=1$，取竖直割线 $x=-4$")
    asymptotes(ax, 2, 4, color=MUTED, lw=1.0)
    plot_hyperbola(ax, 2, 4, xr=(-6.4, 3.1), yr=(-7.5, 7.5), color=HYP)
    A1 = np.array([-2.0, 0.0]); A2 = np.array([2.0, 0.0]); Q = np.array([-4.0, 0.0])
    M = np.array([-4.0, 4 * np.sqrt(3)]); N = np.array([-4.0, -4 * np.sqrt(3)]); P = np.array([-1.0, -2 * np.sqrt(3)])
    plot_line(ax, A1, M, color=ACC, lw=1.5, extend=0.12, xlim=(-6.6, 3.2), ylim=(-7.6, 7.6))
    plot_line(ax, A2, N, color=ACC, lw=1.5, extend=0.12, xlim=(-6.6, 3.2), ylim=(-7.6, 7.6))
    xline = np.linspace(-7.4, 7.4, 2)
    ax.plot([-4, -4], [-7.5, 7.5], color=CYAN, lw=1.3)
    ax.plot([-1, -1], [-7.5, 7.5], color=PURPLE, lw=1.4, ls=(0, (5, 3)))
    for P_, name, col, off in [(A1, "$A_1$", INK, (-5, 4)), (A2, "$A_2$", INK, (5, 4)), (Q, "$Q(-4,0)$", CYAN, (-5, -8)),
                                (M, "$M$", INK, (-6, 4)), (N, "$N$", INK, (-6, -6)), (P, "$P(-1,-2\\sqrt{3})$", PURPLE, (5, -6))]:
        point(ax, *P_, name, color=col, offset=off, ha="right" if off[0] < 0 else "left", va="top" if off[1] < 0 else "bottom", fs=9)
    ax.annotate(r"定直线 $x=-1$", xy=(-0.9, 6.7), fontsize=9, color=PURPLE)
    save(fig, OUT / "q25.png")


def q26():
    fig, ax = new_fig(width=8.0, height=4.8)
    setup_ax(ax, (-2.9, 2.9), (-1.6, 1.7), title=r"$\angle F_1PF_2=90^\circ$：$P$ 在圆 $x^2+y^2=4$ 与椭圆的交点处")
    plot_ellipse(ax, np.sqrt(5), 1.0, color=ELL)
    th = np.linspace(0, 2 * np.pi, 500)
    ax.plot(2 * np.cos(th), 2 * np.sin(th), color=PURPLE, lw=1.4, ls="--")
    F1 = np.array([-2.0, 0.0]); F2 = np.array([2.0, 0.0]); P = np.array([np.sqrt(15) / 2, 0.5])
    shade_poly(ax, [F1, F2, P], color=FILL_AMBER, alpha=0.7)
    ax.plot([F1[0], P[0], F2[0]], [F1[1], P[1], F2[1]], color=GREEN, lw=1.4)
    right_angle(ax, P, F1, F2, size=0.20, color=ACC)
    point(ax, *F1, "$F_1$", color=ACC, offset=(-4, 7), ha="right")
    point(ax, *F2, "$F_2$", color=ACC, offset=(4, 7))
    point(ax, *P, r"$P\left(\frac{\sqrt{15}}{2},\frac{1}{2}\right)$", color=INK, offset=(4, 3), fs=9)
    ax.annotate(r"$|PF_1|\cdot|PF_2|=2$", xy=(-2.6, -1.38), fontsize=9.2, color=INK,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q26.png")


def q27():
    fig, ax = new_fig(width=8.0, height=5.8)
    setup_ax(ax, (-3.6, 4.0), (-3.2, 5.6), title=r"$C:x^2-\frac{y^2}{4}=1$，渐近线 $y=\pm2x$ 与圆 $(x-2)^2+(y-3)^2=1$")
    asymptotes(ax, 1, 2, color=MUTED, lw=1.0)
    plot_hyperbola(ax, 1, 2, xr=(-3.5, 3.9), yr=(-3.1, 5.5), color=HYP)
    th = np.linspace(0, 2 * np.pi, 400)
    ax.plot(2 + np.cos(th), 3 + np.sin(th), color=PURPLE, lw=1.7)
    A = np.array([2.0, 4.0]); B = np.array([1.2, 2.4])
    point(ax, *A, "$A(2,4)$", color=INK, offset=(5, 2))
    point(ax, *B, r"$B\left(\frac{6}{5},\frac{12}{5}\right)$", color=INK, offset=(5, -5), va="top", fs=9)
    point(ax, 2, 3, "圆心 $(2,3)$", color=PURPLE, offset=(5, -7), va="top", fs=8.8)
    ax.annotate(r"$y=2x$", xy=(2.6, 5.2), fontsize=8.8, color=MUTED)
    ax.annotate(r"$y=-2x$（不相交）", xy=(-3.4, 4.9), fontsize=8.5, color=MUTED)
    ax.annotate(r"$|AB|=\frac{4\sqrt{5}}{5}$", xy=(-3.4, -2.85), fontsize=9.2, color=INK,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q27.png")


def q28():
    fig, ax = new_fig(width=8.4, height=5.0)
    setup_ax(ax, (-3.7, 3.7), (-2.9, 2.9), title=r"$C:\frac{x^2}{9}+\frac{y^2}{6}=1$，$\cos\angle F_1PF_2=\frac{3}{5}$ 时 $|OP|=\frac{\sqrt{30}}{2}$")
    plot_ellipse(ax, 3.0, np.sqrt(6), color=ELL)
    F1 = np.array([-np.sqrt(3), 0.0]); F2 = np.array([np.sqrt(3), 0.0]); P = np.array([3 * np.sqrt(2) / 2, np.sqrt(3)]); O = np.array([0.0, 0.0])
    shade_poly(ax, [F1, F2, P], color=FILL_ROSE, alpha=0.55)
    ax.plot([F1[0], P[0], F2[0]], [0, P[1], 0], color=GREEN, lw=1.3)
    ax.plot([0, P[0]], [0, P[1]], color=ACC, lw=1.8)
    angle_arc(ax, P, F1, F2, radius=0.55, color=PURPLE, lw=1.3, label=r"$\theta$", label_offset=0.30, label_fs=9)
    point(ax, *F1, "$F_1$", color=ACC, offset=(-4, 7), ha="right")
    point(ax, *F2, "$F_2$", color=ACC, offset=(4, 7))
    point(ax, *P, r"$P$", color=INK, offset=(5, 3))
    point(ax, 0, 0, "$O$", color=INK, offset=(-5, -9), ha="right", va="top")
    ax.annotate(r"$|OP|=\frac{\sqrt{30}}{2}$", xy=(-3.5, -2.55), fontsize=9.2, color=INK,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q28.png")


def q29():
    fig, axes = new_fig(ncols=2, width=10.2, height=5.4, wspace=0.16)
    # part 1
    ax = setup_ax(axes[0], (-2.2, 15.2), (-2.0, 8.8), title=r"(1) $y^2=4x$ 与 $x-2y+1=0$ 交于 $A,B$")
    plot_parabola(ax, 2, "right", trange=(-0.9, 2.95), color=PAR)
    B = np.array([(4 - 0.536) * 0 + 2 * (4 - 2 * np.sqrt(3)) - 1, 4 - 2 * np.sqrt(3)])
    A = np.array([2 * (4 + 2 * np.sqrt(3)) - 1, 4 + 2 * np.sqrt(3)])
    plot_line(ax, A, B, color=ACC, lw=1.4, extend=0.02)
    point(ax, *A, "$A$", color=INK, offset=(4, 2))
    point(ax, *B, "$B$", color=INK, offset=(4, -6), va="top")
    point(ax, 1, 0, "$F$", color=ACC, offset=(3, -9), va="top")
    ax.annotate(r"$|AB|=4\sqrt{15}$", xy=(5.0, 6.4), fontsize=9, color=ACC)
    # part 2
    ax = setup_ax(axes[1], (-0.9, 3.8), (-1.9, 1.9), title=r"(2) 面积最小时 $M,N$ 关于 $x$ 轴对称")
    plot_parabola(ax, 2, "right", trange=(-0.95, 0.95), color=PAR)
    x0 = 3 - 2 * np.sqrt(2); y0 = 2 * np.sqrt(2) - 2
    M = np.array([x0, y0]); N = np.array([x0, -y0]); F = np.array([1.0, 0.0])
    shade_poly(ax, [F, M, N], color=FILL_TEAL, alpha=0.6)
    ax.plot([F[0], M[0], F[1] * 0 + M[0]], [0, y0, 0], color=GREEN, lw=1.4)
    ax.plot([F[0], N[0]], [0, -y0], color=GREEN, lw=1.4)
    ax.plot([M[0], N[0]], [y0, -y0], color=GREEN, lw=1.4)
    right_angle(ax, F, M, N, size=0.16, color=ACC)
    point(ax, *F, "$F(1,0)$", color=ACC, offset=(4, 6))
    point(ax, *M, "$M$", color=INK, offset=(4, 3))
    point(ax, *N, "$N$", color=INK, offset=(4, -5), va="top")
    ax.annotate(r"$M,N$ 的横坐标 $3-2\sqrt{2}$", xy=(1.25, 1.55), fontsize=8.4, color=INK, ha="center")
    ax.annotate(r"$S_{\min}=12-8\sqrt{2}$", xy=(1.45, -1.62), fontsize=9.2, color=ACC, ha="center",
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q29.png")


def q30():
    fig, ax = new_fig(width=7.6, height=6.0)
    setup_ax(ax, (-5.0, 5.0), (-9.2, 9.2), title=r"$x^2-\frac{y^2}{9}=1$：以 $D(-1,-4)$ 为中点的弦")
    asymptotes(ax, 1, 3, color=MUTED, lw=1.0)
    plot_hyperbola(ax, 1, 3, xr=(-4.9, 4.9), yr=(-9.1, 9.1), color=HYP)
    disc = np.sqrt(64512)
    x1 = (-126 + disc) / 126; x2 = (-126 - disc) / 126
    A = np.array([x1, (9 * x1 - 7) / 4]); B = np.array([x2, (9 * x2 - 7) / 4]); D = np.array([-1.0, -4.0])
    plot_line(ax, A, B, color=ACC, lw=1.5, extend=0.04)
    point(ax, *D, r"$D(-1,-4)$", color=PURPLE, offset=(5, -3), va="top")
    point(ax, *A, "$A$", color=INK, offset=(5, 2))
    point(ax, *B, "$B$", color=INK, offset=(-5, -5), ha="right", va="top")
    ax.annotate(r"$y=\frac{9x-7}{4}$", xy=(0.4, 7.3), fontsize=9, color=ACC)
    ax.annotate(r"$\Delta=64512>0$", xy=(-4.7, -8.7), fontsize=9, color=INK)
    save(fig, OUT / "q30.png")


def q31():
    fig, ax = new_fig(width=8.2, height=5.0)
    setup_ax(ax, (-2.3, 4.4), (-3.1, 3.1), title=r"$y^2=5x$，$A(1,\sqrt{5})$ 到准线 $x=-\frac{5}{4}$ 的距离为 $\frac{9}{4}$")
    plot_parabola(ax, 2.5, "right", trange=(-1.45, 1.88), color=PAR)
    A = np.array([1.0, np.sqrt(5)]); H = np.array([-1.25, np.sqrt(5)])
    ax.plot([-1.25, -1.25], [-3.0, 3.0], color=HYP, lw=1.3, ls=(0, (5, 3)))
    ax.plot([-1.25, 1.0], [np.sqrt(5), np.sqrt(5)], color=ACC, lw=1.8)
    dashed_seg(ax, (1.25, 0), A, color=GREEN, lw=1.3, ls="--")
    point(ax, *A, r"$A(1,\sqrt{5})$", color=INK, offset=(5, 2))
    point(ax, *H, r"$H$", color=HYP, offset=(-5, 2), ha="right")
    point(ax, 1.25, 0, r"$F\left(\frac{5}{4},0\right)$", color=ACC, offset=(4, -10), va="top")
    ax.annotate(r"$\frac{9}{4}$", xy=(-0.12, 2.55), fontsize=10, color=ACC, ha="center")
    ax.annotate(r"$x=-\frac{5}{4}$", xy=(-1.25, -2.85), fontsize=8.8, color=HYP, ha="center")
    save(fig, OUT / "q31.png")


def q32():
    fig, ax = new_fig(width=7.6, height=5.8)
    setup_ax(ax, (-3.4, 3.4), (-1.2, 6.2), title=r"$\frac{y^2}{9}+\frac{x^2}{4}=1$：$MN$ 的中点为定点 $(0,3)$")
    plot_ellipse(ax, 2.0, 3.0, color=ELL)
    A = np.array([-2.0, 0.0]); T = np.array([-2.0, 3.0])
    k = -0.5
    Xs = np.sort(np.roots([10, -48, 36]))
    P_ = np.array([Xs[1] - 2, -0.5 * Xs[1] + 3]); Q_ = np.array([Xs[0] - 2, -0.5 * Xs[0] + 3])
    M = np.array([0.0, 2 * (P_[1] / (P_[0] + 2))]); N = np.array([0.0, 2 * (Q_[1] / (Q_[0] + 2))]); C = np.array([0.0, 3.0])
    plot_line(ax, P_, Q_, color=ACC, lw=1.5, extend=0.06, xlim=(-3.4, 3.4), ylim=(-1.2, 6.2))
    ax.plot([A[0], P_[0]], [A[1], P_[1]], color=GREEN, lw=1.3)
    ax.plot([A[0], Q_[0]], [A[1], Q_[1]], color=GREEN, lw=1.3)
    point(ax, *M, "$M(0,2p)$", color=GREEN, offset=(5, 2), fs=8.6)
    point(ax, *N, "$N(0,2q)$", color=GREEN, offset=(5, 2), fs=8.6)
    point(ax, *C, "定点 $(0,3)$", color=PURPLE, offset=(5, -7), va="top", fs=9)
    point(ax, *A, "$A(-2,0)$", color=INK, offset=(-5, -8), ha="right", va="top", fs=8.8)
    point(ax, *T, "$(-2,3)$", color=ACC, offset=(-5, 2), ha="right", fs=8.8)
    point(ax, *P_, "$P$", color=INK, offset=(4, 3), fs=8.8)
    point(ax, *Q_, "$Q$", color=INK, offset=(-5, 2), ha="right", fs=8.8)
    ax.annotate(r"$p+q=3$", xy=(1.05, 4.85), fontsize=9.2, color=GREEN)
    save(fig, OUT / "q32.png")


if __name__ == "__main__":
    q20(); q21(); q22(); q23(); q24(); q25(); q26(); q27(); q28(); q29(); q30(); q31(); q32()
    print("2023 figures done")
