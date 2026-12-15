# -*- coding: utf-8 -*-
"""Figures for Appendix A examples."""
import numpy as np
from pathlib import Path
from figlib import *

OUT = Path(__file__).resolve().parents[2] / "assets" / "figures"
OUT.mkdir(parents=True, exist_ok=True)


def a1():
    fig, ax = new_fig(width=8.4, height=5.2)
    setup_ax(ax, (-1.9, 5.4), (-1.3, 5.1), title=r"$P(4,4)$ 处切线 $l$ 是 $FH$ 的垂直平分线（$F(1,0)$，$H(-1,4)$）")
    plot_parabola(ax, 2, "right", trange=(-1.06, 1.3), color=PAR)
    ax.plot([-1, -1], [-1.2, 5.0], color=HYP, lw=1.3, ls=(0, (5, 3)))
    P = np.array([4.0, 4.0]); F = np.array([1.0, 0.0]); H = np.array([-1.0, 4.0]); M0 = np.array([0.0, 2.0])
    plot_line(ax, P, (0, 2), color=ACC, lw=1.8, extend=0.08)
    dashed_seg(ax, P, H, color=GREEN, lw=1.2)
    dashed_seg(ax, P, F, color=GREEN, lw=1.5)
    ax.plot([F[0], H[0]], [F[1], H[1]], color=PURPLE, lw=1.3, ls="--")
    right_angle(ax, M0, P, F, size=0.28, color=PURPLE)
    point(ax, *P, "$P(4,4)$", color=INK, offset=(5, 3))
    point(ax, *F, "$F(1,0)$", color=ACC, offset=(5, -9), va="top")
    point(ax, *H, "$H(-1,4)$", color=INK, offset=(-5, 3), ha="right")
    point(ax, *M0, "$M_0(0,2)$", color=PURPLE, offset=(5, 3))
    ax.annotate(r"$PH=PF=5$", xy=(1.4, 4.2), fontsize=9.2, color=GREEN, ha="center")
    ax.annotate(r"$l:y=\frac{1}{2}x+2$", xy=(2.0, 3.25), fontsize=8.8, color=ACC)
    ax.annotate(r"准线 $x=-1$", xy=(-1.0, -1.05), fontsize=8.6, color=HYP, ha="center")
    save(fig, OUT / "a1.png")


def a2():
    fig, ax = new_fig(width=8.4, height=5.2)
    setup_ax(ax, (-2.9, 5.4), (-1.1, 5.2), title=r"过 $Q(2,3)$ 的两条切线切于 $A(1,2),B(4,4)$；切点弦过定点 $(-2,0)$")
    plot_parabola(ax, 2, "right", trange=(-1.0, 1.15), color=PAR)
    Q = np.array([2.0, 3.0]); A = np.array([1.0, 2.0]); B = np.array([4.0, 4.0]); T = np.array([-2.0, 0.0])
    plot_line(ax, Q, A, color=ACC, lw=1.5, extend=0.02)
    plot_line(ax, Q, B, color=ACC, lw=1.5, extend=0.02)
    plot_line(ax, T, B, color=GREEN, lw=1.7, extend=0.0)
    point(ax, *Q, "$Q(2,3)$", color=ACC, offset=(5, 2))
    point(ax, *A, "$A(1,2)$", color=INK, offset=(-5, 5), ha="right")
    point(ax, *B, "$B(4,4)$", color=INK, offset=(5, 2))
    point(ax, *T, "定点 $(-2,0)$", color=GREEN, offset=(4, -8), va="top", fs=8.8)
    ax.annotate(r"$y=x+1$", xy=(-0.1, 0.75), fontsize=8.6, color=ACC)
    ax.annotate(r"$2y=x+4$", xy=(2.4, 4.55), fontsize=8.6, color=ACC)
    ax.annotate(r"$AB:2x-3y+4=0$", xy=(0.1, -0.85), fontsize=8.8, color=GREEN)
    save(fig, OUT / "a2.png")


def a3():
    fig, ax = new_fig(width=7.8, height=5.6)
    setup_ax(ax, (-4.9, 4.9), (-4.4, 4.4), title=r"$E$ 与 $H$ 的四个交点 $(\pm2,\pm3)$ 共圆 $x^2+y^2=13$")
    plot_ellipse(ax, 4.0, np.sqrt(12), color=ELL)
    plot_hyperbola(ax, 1.0, np.sqrt(3), xr=(-4.8, 4.8), yr=(-4.3, 4.3), color=HYP)
    th = np.linspace(0, 2 * np.pi, 600)
    ax.plot(np.sqrt(13) * np.cos(th), np.sqrt(13) * np.sin(th), color=PURPLE, lw=1.5, ls="--")
    for xx in (-2, 2):
        for yy in (-3, 3):
            point(ax, xx, yy, f"$({xx},{yy})$" if (xx == 2 and yy == 3) else None, color=INK, offset=(5, 2))
    point(ax, 2, 0, "$F_2(2,0)$", color=ACC, offset=(4, -8), va="top", fs=8.6)
    point(ax, -2, 0, "$F_1(-2,0)$", color=ACC, offset=(-4, 8), ha="right", fs=8.6)
    ax.annotate(r"$E:\frac{x^2}{16}+\frac{y^2}{12}=1$", xy=(-4.6, 3.9), fontsize=8.5, color=ELL)
    ax.annotate(r"$H:x^2-\frac{y^2}{3}=1$", xy=(2.3, 3.9), fontsize=8.5, color=HYP)
    ax.annotate(r"$x^2+y^2=13$", xy=(-1.35, -4.1), fontsize=8.8, color=PURPLE)
    save(fig, OUT / "a3.png")


def a4():
    fig, ax = new_fig(width=8.4, height=5.2)
    setup_ax(ax, (-2.5, 4.5), (-2.4, 2.4), title=r"$P(4,0)$ 的切点弦 $x=1$（极线）；$\frac{1}{|PM|}+\frac{1}{|PN|}=\frac{2}{|PQ|}$")
    plot_ellipse(ax, 2.0, np.sqrt(3), color=ELL)
    P = np.array([4.0, 0.0]); A = np.array([1.0, 1.5]); B = np.array([1.0, -1.5])
    ax.plot([P[0], A[0]], [P[1], A[1]], color=ACC, lw=1.3)
    ax.plot([P[0], B[0]], [P[1], B[1]], color=ACC, lw=1.3)
    ax.plot([1, 1], [-2.25, 2.25], color=PURPLE, lw=1.5, ls=(0, (5, 3)))
    k = 0.4
    M = np.array([1.6923, 0.4 * (1.6923 - 4)]); N = np.array([-0.2857, 0.4 * (-0.2857 - 4)]); Q = np.array([1.0, 0.4 * (1 - 4)])
    plot_line(ax, P, N, color=GREEN, lw=1.5, extend=0.03)
    point(ax, *P, "$P(4,0)$", color=ACC, offset=(4, 6))
    point(ax, *A, r"$A(1,\frac{3}{2})$", color=ACC, offset=(5, 2), fs=8.8)
    point(ax, *B, r"$B(1,-\frac{3}{2})$", color=ACC, offset=(5, -4), va="top", fs=8.8)
    point(ax, *M, "$M$", color=INK, offset=(4, 4))
    point(ax, *N, "$N$", color=INK, offset=(-5, -6), ha="right", va="top")
    point(ax, *Q, "$Q$", color=PURPLE, offset=(5, -2))
    ax.annotate(r"切点弦/极线 $x=1$", xy=(0.9, 1.95), fontsize=8.7, color=PURPLE)
    save(fig, OUT / "a4.png")


if __name__ == "__main__":
    a1(); a2(); a3(); a4()
    print("appendix figures done")
