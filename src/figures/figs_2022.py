# -*- coding: utf-8 -*-
"""Figures for 2022 questions."""
import numpy as np
from pathlib import Path
from figlib import *

OUT = Path(__file__).resolve().parents[2] / "assets" / "figures"
OUT.mkdir(parents=True, exist_ok=True)


def q33():
    fig, ax = new_fig(width=7.6, height=5.8)
    setup_ax(ax, (-1.9, 3.3), (-1.5, 7.4), title=r"$C:x^2=y$，$AB:y=2x-1$ 与 $C$ 相切，过 $B(0,-1)$ 的割线交 $C$ 于 $P,Q$")
    xs = np.linspace(-1.7, 2.7, 500)
    ax.plot(xs, xs ** 2, color=PAR, lw=2.3)
    ax.axhline(-0.25, color=HYP, lw=1.1, ls=(0, (5, 3)))
    A = np.array([1.0, 1.0]); B = np.array([0.0, -1.0])
    plot_line(ax, A, B, color=ACC, lw=1.5, extend=0.02)
    P = np.array([(3 + np.sqrt(5)) / 2, 0.0]); P[1] = P[0] ** 2
    Q = np.array([(3 - np.sqrt(5)) / 2, 0.0]); Q[1] = Q[0] ** 2
    plot_line(ax, P, Q, color=GREEN, lw=1.5, extend=0.02)
    point(ax, *A, "$A(1,1)$", color=ACC, offset=(5, 3))
    point(ax, *B, "$B(0,-1)$", color=INK, offset=(-5, -7), ha="right", va="top")
    point(ax, *P, "$P$", color=INK, offset=(4, 4))
    point(ax, *Q, "$Q$", color=INK, offset=(-5, 0), ha="right", va="top")
    ax.annotate(r"准线 $y=-\frac{1}{4}$", xy=(-1.8, -0.1), fontsize=8.5, color=HYP)
    ax.annotate(r"$y=2x-1$", xy=(1.8, 2.9), fontsize=8.8, color=ACC)
    ax.annotate(r"$y=3x-1$", xy=(2.1, 5.3), fontsize=8.8, color=GREEN)
    save(fig, OUT / "q33.png")


def q34():
    fig, ax = new_fig(width=8.2, height=5.4)
    a = 13 / 4; b = 13 * np.sqrt(3) / 8; c = 13 / 8
    setup_ax(ax, (-4.3, 4.3), (-3.5, 3.5), title=r"$e=\frac{1}{2}$：$DE$ 是 $AF_2$ 的垂直平分线，$AD=DF_2$，$AE=EF_2$")
    plot_ellipse(ax, a, b, color=ELL)
    A = np.array([0.0, b]); F1 = np.array([-c, 0.0]); F2 = np.array([c, 0.0])
    D = np.array([-0.5 + 3 * np.sqrt(3) / 2, (-0.5 + 3 * np.sqrt(3) / 2 + c) / np.sqrt(3)])
    E = np.array([-3 * np.sqrt(3) / 2 - 0.5, (-3 * np.sqrt(3) / 2 - 0.5 + c) / np.sqrt(3)])
    shade_poly(ax, [A, D, E], color=FILL_ROSE, alpha=0.5)
    plot_line(ax, D, E, color=ACC, lw=1.6, extend=0.03)
    ax.plot([A[0], F2[0]], [A[1], F2[1]], color=MUTED, lw=1.0, ls="--")
    dashed_seg(ax, A, D, color=GREEN, lw=1.1, ls="--")
    dashed_seg(ax, D, F2, color=GREEN, lw=1.1, ls="--")
    dashed_seg(ax, A, E, color=PURPLE, lw=1.1, ls="--")
    dashed_seg(ax, E, F2, color=PURPLE, lw=1.1, ls="--")
    point(ax, *A, "$A$", color=INK, offset=(4, 3))
    point(ax, *F1, "$F_1$", color=ACC, offset=(-4, 7), ha="right")
    point(ax, *F2, "$F_2$", color=ACC, offset=(4, 7))
    point(ax, *D, "$D$", color=INK, offset=(5, 2))
    point(ax, *E, "$E$", color=INK, offset=(-5, -7), ha="right", va="top")
    ax.annotate(r"$AD=DF_2,\ AE=EF_2$，周长 $=4a=13$", xy=(-4.1, -3.2), fontsize=8.7, color=INK,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q34.png")


def q35():
    fig, ax = new_fig(width=8.3, height=5.2)
    setup_ax(ax, (-3.2, 7.2), (-4.6, 3.1), title=r"$\frac{x^2}{2}-y^2=1$：$k_{AP}=\sqrt{2},\ k_{AQ}=-\sqrt{2}$，$k_{PQ}=-1$")
    asymptotes(ax, np.sqrt(2), 1.0, color=MUTED, lw=1.0)
    plot_hyperbola(ax, np.sqrt(2), 1.0, xr=(-3.1, 7.1), yr=(-4.5, 3.0), color=HYP)
    A = np.array([2.0, 1.0])
    t = np.sqrt(2)
    X1 = 4 * (t - 1) / (1 - 2 * t * t); X2 = -4 * (t + 1) / (1 - 2 * t * t)
    P = np.array([2 + X1, 1 + t * X1]); Q = np.array([2 + X2, 1 - t * X2])
    shade_poly(ax, [A, P, Q], color=FILL_TEAL, alpha=0.55)
    plot_line(ax, P, Q, color=ACC, lw=1.6, extend=0.04)
    ax.plot([A[0], P[0]], [A[1], P[1]], color=GREEN, lw=1.3)
    ax.plot([A[0], Q[0]], [A[1], Q[1]], color=GREEN, lw=1.3)
    point(ax, *A, "$A(2,1)$", color=INK, offset=(5, 3))
    point(ax, *P, "$P$", color=INK, offset=(-5, 4), ha="right")
    point(ax, *Q, "$Q$", color=INK, offset=(5, -5), va="top")
    ax.annotate(r"$k_{AP}=\sqrt{2}$", xy=(2.2, 1.75), fontsize=8.7, color=GREEN)
    ax.annotate(r"$k_{AQ}=-\sqrt{2}$", xy=(3.3, -0.5), fontsize=8.7, color=GREEN)
    ax.annotate(r"$S_{\triangle PAQ}=\frac{16\sqrt{2}}{9}$", xy=(-3.0, -4.3), fontsize=8.9, color=INK,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q35.png")


def q36():
    fig, ax = new_fig(width=8.2, height=5.2)
    setup_ax(ax, (-0.9, 3.5), (-2.2, 3.1), title=r"$y^2=4x$：$|AF|=|AM|=\frac{5}{2}$，$A$ 在 $FM$ 的垂直平分线上")
    plot_parabola(ax, 2, "right", trange=(-1.25, 1.45), color=PAR)
    F = np.array([1.0, 0.0]); M = np.array([2.0, 0.0]); A = np.array([1.5, np.sqrt(6)]); B = np.array([2 / 3, -2 * np.sqrt(6) / 3])
    plot_line(ax, A, B, color=ACC, lw=1.6, extend=0.05)
    ax.plot([A[0], F[0]], [A[1], 0], color=GREEN, lw=1.2, ls="--")
    ax.plot([A[0], M[0]], [A[1], 0], color=GREEN, lw=1.2, ls="--")
    ax.plot([0, B[0]], [0, B[1]], color=PURPLE, lw=1.1, ls="--")
    ax.plot([B[0], M[0]], [B[1], 0], color=PURPLE, lw=1.1, ls="--")
    point(ax, *F, "$F$", color=ACC, offset=(-2, -10), ha="right", va="top")
    point(ax, *M, "$M(2,0)$", color=ACC, offset=(4, -9), va="top")
    point(ax, *A, r"$A\left(\frac{3}{2},\sqrt{6}\right)$", color=INK, offset=(5, 3), fs=9.2)
    point(ax, *B, r"$B\left(\frac{2}{3},-\frac{2\sqrt{6}}{3}\right)$", color=INK, offset=(5, -4), va="top", fs=8.8)
    point(ax, 0, 0, "$O$", color=INK, offset=(-4, -10), ha="right", va="top")
    ax.annotate(r"$k_{AB}=2\sqrt{6}$", xy=(0.25, 2.55), fontsize=9, color=ACC)
    save(fig, OUT / "q36.png")


def q37():
    fig, ax = new_fig(width=8.2, height=5.0)
    setup_ax(ax, (-0.9, 3.4), (-0.7, 2.5), title=r"$x^2+2y^2=6$，$|MA|=|NB|$：$AB$ 的中点与 $MN$ 的中点重合")
    plot_ellipse(ax, np.sqrt(6), np.sqrt(3), color=ELL)
    M = np.array([2 * np.sqrt(2), 0.0]); N = np.array([0.0, 2.0])
    A = np.array([np.sqrt(2) + 1, 1 - np.sqrt(2) / 2]); B = np.array([np.sqrt(2) - 1, 1 + np.sqrt(2) / 2]); C = np.array([np.sqrt(2), 1.0])
    plot_line(ax, M, N, color=ACC, lw=1.6, extend=0.05)
    dashed_seg(ax, M, A, color=GREEN, lw=2.5)
    dashed_seg(ax, N, B, color=PURPLE, lw=2.5)
    point(ax, *M, r"$M(2\sqrt{2},0)$", color=ACC, offset=(-3, -10), ha="right", va="top", fs=8.8)
    point(ax, *N, "$N(0,2)$", color=ACC, offset=(-5, 3), ha="right")
    point(ax, *A, "$A$", color=INK, offset=(4, 3))
    point(ax, *B, "$B$", color=INK, offset=(4, -5), va="top")
    point(ax, *C, r"中点 $(\sqrt{2},1)$", color=PURPLE, offset=(4, -6), va="top", fs=8.6)
    ax.annotate(r"$l:x+\sqrt{2}y-2\sqrt{2}=0$", xy=(0.55, 2.15), fontsize=8.8, color=ACC)
    save(fig, OUT / "q37.png")


def q38():
    fig, ax = new_fig(width=7.8, height=5.8)
    setup_ax(ax, (-3.2, 4.6), (-4.6, 6.2), title=r"$x^2-\frac{y^2}{3}=1$：$M$ 为 $AB$ 中点，$PQ\parallel AB$（$t=3,q=\frac{3}{2}$）")
    asymptotes(ax, 1, np.sqrt(3), color=MUTED, lw=1.0)
    plot_hyperbola(ax, 1, np.sqrt(3), xr=(-3.1, 4.5), yr=(-4.5, 6.1), color=HYP)
    A = np.array([3.0, 3 * np.sqrt(3)]); B = np.array([1.5, -1.5 * np.sqrt(3)]); F = np.array([2.0, 0.0])
    M = np.array([2.25, 1.5 * np.sqrt(3) / 2]); P = np.array([5 / 3, np.sqrt(3) * (3 - 1 / 3) / 2]); Q = np.array([13 / 12, np.sqrt(3) * (2 / 3 - 1.5) / 2])
    plot_line(ax, A, B, color=ACC, lw=1.6, extend=0.08)
    plot_line(ax, P, Q, color=GREEN, lw=1.6, extend=0.08)
    plot_line(ax, M, F, color=PURPLE, lw=1.0, ls=":", extend=0.0)
    point(ax, *A, "$A$", color=INK, offset=(5, 2))
    point(ax, *B, "$B$", color=INK, offset=(-5, -5), ha="right", va="top")
    point(ax, *F, "$F(2,0)$", color=ACC, offset=(4, -9), va="top")
    point(ax, *M, "$M$", color=PURPLE, offset=(-5, 4), ha="right")
    point(ax, *P, "$P$", color=GREEN, offset=(-5, 2), ha="right")
    point(ax, *Q, "$Q$", color=GREEN, offset=(5, -4), va="top")
    ax.annotate(r"$|MA|=|MB|$", xy=(-3.0, 5.8), fontsize=8.7, color=PURPLE)
    ax.annotate(r"$PQ\parallel AB$", xy=(3.35, -3.5), fontsize=8.7, color=GREEN)
    save(fig, OUT / "q38.png")


def q39():
    fig, ax = new_fig(width=8.2, height=4.8)
    setup_ax(ax, (-3.9, 3.9), (-0.8, 3.5), title=r"$\frac{x^2}{9}+\frac{y^2}{8}=1$：$\overrightarrow{BA_1}\cdot\overrightarrow{BA_2}=b^2-a^2=-c^2=-1$")
    plot_ellipse(ax, 3.0, np.sqrt(8), color=ELL)
    A1 = np.array([-3.0, 0.0]); A2 = np.array([3.0, 0.0]); B = np.array([0.0, np.sqrt(8)])
    ax.plot([B[0], A1[0]], [B[1], A1[1]], color=ACC, lw=1.5)
    ax.plot([B[0], A2[0]], [B[1], A2[1]], color=HYP, lw=1.5)
    point(ax, *A1, "$A_1(-3,0)$", color=INK, offset=(-4, -8), ha="right", va="top")
    point(ax, *A2, "$A_2(3,0)$", color=INK, offset=(4, -8), va="top")
    point(ax, *B, r"$B(0,2\sqrt{2})$", color=INK, offset=(4, 3))
    ax.annotate(r"$e=\frac{1}{3},\ c=1$", xy=(-3.7, 3.1), fontsize=9, color=INK)
    save(fig, OUT / "q39.png")


def q40():
    fig, ax = new_fig(width=7.6, height=5.6)
    setup_ax(ax, (-3.1, 3.1), (-3.8, 3.8), title=r"取 $a=1,\ b=\sqrt{3}$：$y=2x$ 比渐近线更陡，与双曲线无公共点")
    asymptotes(ax, 1, np.sqrt(3), color=MUTED, lw=1.0)
    plot_hyperbola(ax, 1, np.sqrt(3), xr=(-3.0, 3.0), yr=(-3.7, 3.7), color=HYP)
    plot_line(ax, (0, 0), (1.3, 2.6), color=ACC, lw=1.8, extend=0.0)
    point(ax, 1, 0, "$A_2$", color=HYP, offset=(4, 7))
    point(ax, -1, 0, "$A_1$", color=HYP, offset=(-4, 7), ha="right")
    ax.annotate(r"$y=2x$（与 $C$ 无公共点）", xy=(-2.95, 3.3), fontsize=8.6, color=ACC)
    ax.annotate(r"渐近线 $y=\pm\sqrt{3}x$", xy=(0.55, -3.55), fontsize=8.5, color=MUTED)
    save(fig, OUT / "q40.png")


def q41():
    fig, ax = new_fig(width=8.0, height=4.8)
    setup_ax(ax, (-2.6, 2.6), (-1.35, 1.7), title=r"$\frac{x^2}{4}+y^2=1$：$k_{AP}\cdot k_{AQ}=\frac{1}{4}$，$e=\frac{\sqrt{3}}{2}$")
    plot_ellipse(ax, 2.0, 1.0, color=ELL)
    A = np.array([-2.0, 0.0]); P = np.array([1.0, np.sqrt(3) / 2]); Q = np.array([-1.0, np.sqrt(3) / 2])
    ax.plot([A[0], P[0]], [0, P[1]], color=ACC, lw=1.5)
    ax.plot([A[0], Q[0]], [0, Q[1]], color=GREEN, lw=1.5)
    point(ax, *A, "$A(-2,0)$", color=INK, offset=(-4, -8), ha="right", va="top")
    point(ax, *P, r"$P\left(1,\frac{\sqrt{3}}{2}\right)$", color=ACC, offset=(4, 2), fs=9)
    point(ax, *Q, r"$Q\left(-1,\frac{\sqrt{3}}{2}\right)$", color=GREEN, offset=(-4, 2), ha="right", fs=9)
    ax.annotate(r"$k_{AP}k_{AQ}=\frac{b^2}{a^2}=\frac{1}{4}$", xy=(0.15, 1.42), fontsize=8.8, color=INK, ha="center")
    save(fig, OUT / "q41.png")


def q42():
    fig, ax = new_fig(width=7.4, height=5.2)
    setup_ax(ax, (-2.7, 2.7), (-2.0, 4.3), title=r"$y^2-3x^2=1$：渐近线 $y=\pm\sqrt{3}x$ 与圆 $x^2+(y-2)^2=1$ 相切")
    asymptotes(ax, 1, np.sqrt(3), orient="vertical", color=MUTED, lw=1.0)
    plot_hyperbola(ax, 1, np.sqrt(3), orient="vertical", xr=(-2.6, 2.6), yr=(-1.9, 4.2), color=HYP)
    th = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(th), 2 + np.sin(th), color=PURPLE, lw=1.8)
    # tangent points: foot of (0,2) onto y=sqrt3 x -> line sqrt3 x - y=0
    di = np.sqrt(3); # foot t = (sqrt3*0 -1*2)/(3+1) = -0.5 -> x = 0 + sqrt3*(-0.5)= -sqrt3/2, y=2+(-1)*(-0.5)=2.5
    T1 = np.array([-np.sqrt(3) / 2, 2.5]); T2 = np.array([np.sqrt(3) / 2, 2.5])
    point(ax, *T1, None, color=PURPLE, size=24); point(ax, *T2, None, color=PURPLE, size=24)
    point(ax, 0, 2, "圆心 $(0,2)$", color=PURPLE, offset=(-5, 3), ha="right", fs=8.8)
    ax.annotate(r"$m=\frac{\sqrt{3}}{3}$", xy=(-2.55, 3.9), fontsize=9.2, color=INK)
    save(fig, OUT / "q42.png")


def q43():
    fig, ax = new_fig(width=9.6, height=4.8)
    setup_ax(ax, (-1.8, 16.2), (-4.5, 8.6), title=r"$y^2=4x$：$k_{MN}=\sqrt{2}$，$k_{AB}=\frac{\sqrt{2}}{2}$ 时 $\alpha-\beta$ 最大，$AB:x-\sqrt{2}y-4=0$")
    plot_parabola(ax, 2, "right", trange=(-2.05, 2.05), color=PAR)
    t = (np.sqrt(2) + np.sqrt(6)) / 2
    M = np.array([t * t, 2 * t]); N = np.array([1 / (t * t), -2 / t])
    a = -2 / t; b = 2 * t
    A = np.array([a * a, 2 * a]); B = np.array([b * b, 2 * b])
    F = np.array([1.0, 0.0]); D = np.array([2.0, 0.0])
    plot_line(ax, M, N, color=ACC, lw=1.5, extend=0.02)
    plot_line(ax, A, B, color=GREEN, lw=1.6, extend=0.02)
    ax.plot([M[0], D[0], N[0]], [M[1], 0, N[1]], color=PURPLE, lw=1.0, ls="--")
    ax.plot([D[0], A[0]], [0, A[1]], color=PURPLE, lw=1.0, ls="--")
    ax.plot([D[0], B[0]], [0, B[1]], color=PURPLE, lw=1.0, ls="--")
    point(ax, *M, "$M$", color=INK, offset=(4, 3))
    point(ax, *N, "$N$", color=INK, offset=(4, -4), va="top")
    point(ax, *A, "$A$", color=INK, offset=(4, -5), va="top")
    point(ax, *B, "$B$", color=INK, offset=(-5, 2), ha="right")
    point(ax, *F, "$F$", color=ACC, offset=(3, -10), va="top")
    point(ax, *D, "$D$", color=PURPLE, offset=(4, 6))
    ax.annotate(r"$AB:x-\sqrt{2}y-4=0$", xy=(9.0, 7.6), fontsize=9, color=GREEN,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q43.png")


def q44():
    fig, ax = new_fig(width=8.2, height=4.8)
    setup_ax(ax, (-1.5, 3.9), (-2.6, 2.6), title=r"$y^2=4x$：$F(1,0)$，$B(3,0)$，$|AF|=|BF|=2$，$|AB|=2\sqrt{2}$")
    plot_parabola(ax, 2, "right", trange=(-1.25, 1.28), color=PAR)
    F = np.array([1.0, 0.0]); B = np.array([3.0, 0.0]); A = np.array([1.0, 2.0]); A2 = np.array([1.0, -2.0])
    th = np.linspace(0, 2 * np.pi, 400)
    ax.plot(1 + 2 * np.cos(th), 2 * np.sin(th), color=PURPLE, lw=1.3, ls="--")
    ax.plot([F[0], A[0], B[0]], [0, 2.0, 0], color=GREEN, lw=1.4)
    ax.plot([A[0], B[0]], [2.0, 0], color=ACC, lw=1.6)
    ax.plot([A[0], A2[0]], [2.0, -2.0], color=MUTED, lw=0.8, ls=":")
    point(ax, *F, "$F$", color=ACC, offset=(3, -10), va="top")
    point(ax, *B, "$B(3,0)$", color=INK, offset=(4, -9), va="top")
    point(ax, *A, "$A(1,2)$", color=INK, offset=(5, 2))
    point(ax, *A2, "$A'(1,-2)$", color=MUTED, offset=(5, -3), fs=8.8)
    ax.annotate(r"$|AF|=|BF|=2$", xy=(-1.3, 2.25), fontsize=8.8, color=GREEN)
    save(fig, OUT / "q44.png")


def q45():
    fig, axes = new_fig(ncols=2, width=10.2, height=5.2, wspace=0.14)
    # panel C: e=sqrt13/2, a=1,b=1.5, slope 2/3
    ax = setup_ax(axes[0], (-2.9, 3.4), (-1.7, 3.3), title=r"构型一：$e=\frac{\sqrt{13}}{2}$（$b=\frac{3}{2}a$），N 在右支")
    a = 1.0; b = 1.5; c = np.sqrt(13) / 2
    setup_ax(ax, (-2.9, 3.4), (-1.7, 3.3), title=r"构型一：$e=\frac{\sqrt{13}}{2}$（$b=\frac{3}{2}a$），N 在右支")
    asymptotes(ax, a, b, color=MUTED, lw=0.9)
    plot_hyperbola(ax, a, b, xr=(-2.8, 3.3), yr=(-1.65, 3.25), color=HYP)
    th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(a * np.cos(th), a * np.sin(th), color=PURPLE, lw=1.2, ls="--")
    F1 = np.array([-c, 0.0]); F2 = np.array([c, 0.0])
    line = lambda x: (2 / 3) * (x + c)
    ax.plot([-2.85, 2.0], [line(-2.85), line(2.0)], color=ACC, lw=1.5)
    N = np.array([1.9414506868, line(1.9414506868)]); M = np.array([-1.0539303728, line(-1.0539303728)])
    ax.plot([F1[0], N[0], F2[0]], [0, N[1], 0], color=GREEN, lw=1.1, ls="--")
    point(ax, *F1, "$F_1$", color=ACC, offset=(-4, 6), ha="right")
    point(ax, *F2, "$F_2$", color=ACC, offset=(4, 6))
    point(ax, *N, "$N$", color=INK, offset=(5, 2))
    point(ax, *M, "$M$", color=INK, offset=(-5, -6), ha="right", va="top")
    point(ax, 0, 0, "$O$", color=INK, offset=(-4, -9), ha="right", va="top")
    # panel A: e=sqrt5/2, a=1,b=0.5, slope 2
    ax = setup_ax(axes[1], (-2.8, 1.6), (-1.25, 1.45), title=r"构型二：$e=\frac{\sqrt{5}}{2}$（$b=\frac{1}{2}a$），N 在左支")
    a = 1.0; b = 0.5; c = np.sqrt(5) / 2
    asymptotes(ax, a, b, color=MUTED, lw=0.9)
    plot_hyperbola(ax, a, b, xr=(-2.75, 1.55), yr=(-1.2, 1.4), color=HYP)
    th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(a * np.cos(th), a * np.sin(th), color=PURPLE, lw=1.2, ls="--")
    F1 = np.array([-c, 0.0]); F2 = np.array([c, 0.0])
    line2 = lambda x: 2 * (x + c)
    ax.plot([-2.75, 0.1], [line2(-2.75), line2(0.1)], color=ACC, lw=1.5)
    N = np.array([-1.3416407865, line2(-1.3416407865)]); M = np.array([-1.0434983895, line2(-1.0434983895)])
    ax.plot([F1[0], N[0], F2[0]], [0, N[1], 0], color=GREEN, lw=1.1, ls="--")
    point(ax, *F1, "$F_1$", color=ACC, offset=(-4, 6), ha="right")
    point(ax, *F2, "$F_2$", color=ACC, offset=(4, 6))
    point(ax, *N, "$N$", color=INK, offset=(-5, -7), ha="right", va="top")
    point(ax, *M, "$M$", color=INK, offset=(5, 3))
    point(ax, 0, 0, "$O$", color=INK, offset=(-4, -9), ha="right", va="top")
    save(fig, OUT / "q45.png")


def q46():
    fig, ax = new_fig(width=8.2, height=5.2)
    setup_ax(ax, (-2.6, 2.6), (-2.6, 2.5), title=r"$\frac{x^2}{3}+\frac{y^2}{4}=1$：$HN$ 过定点 $A(0,-2)$")
    plot_ellipse(ax, np.sqrt(3), 2.0, color=ELL)
    A = np.array([0.0, -2.0]); B = np.array([1.5, -1.0]); P = np.array([1.0, -2.0])
    x1 = 0.7836116249; x2 = -1.6407544820
    M = np.array([x1, -(x1 - 1) - 2]); N = np.array([x2, -(x2 - 1) - 2])
    xT = 1.5 * (M[1] + 2); T = np.array([xT, M[1]]); H = np.array([2 * xT - M[0], M[1]])
    plot_line(ax, A, B, color=MUTED, lw=1.1, ls=(0, (4, 3)), extend=0.05)
    plot_line(ax, P, M, color=ACC, lw=1.4, extend=0.04)
    plot_line(ax, H, A, color=PURPLE, lw=1.7, extend=0.02)
    plot_line(ax, H, N, color=PURPLE, lw=1.0, ls="--", extend=0.0)
    point(ax, *A, "$A(0,-2)$", color=PURPLE, offset=(4, -8), va="top")
    point(ax, *B, r"$B\left(\frac{3}{2},-1\right)$", color=MUTED, offset=(4, 3), fs=8.8)
    point(ax, *P, "$P(1,-2)$", color=ACC, offset=(4, -8), va="top")
    point(ax, *M, "$M$", color=INK, offset=(5, -2), va="top")
    point(ax, *N, "$N$", color=INK, offset=(-5, 3), ha="right")
    point(ax, *T, "$T$", color=GREEN, offset=(-4, 4), ha="right")
    point(ax, *H, "$H$", color=PURPLE, offset=(-5, -5), ha="right", va="top")
    ax.annotate(r"$A,H,N$ 共线", xy=(1.1, -2.35), fontsize=9, color=PURPLE, ha="center")
    save(fig, OUT / "q46.png")


if __name__ == "__main__":
    q33(); q34(); q35(); q36(); q37(); q38(); q39(); q40(); q41(); q42(); q43(); q44(); q45(); q46()
    print("2022 figures done")
