# -*- coding: utf-8 -*-
"""Figures for 2024 questions."""
import numpy as np
from pathlib import Path
from figlib import *

OUT = Path(__file__).resolve().parents[2] / "assets" / "figures"
OUT.mkdir(parents=True, exist_ok=True)


def q13():
    fig, ax = new_fig(width=8.4, height=5.2)
    a, b, c = 4.0, 2 * np.sqrt(5), 6.0
    setup_ax(ax, (-9.5, 9.5), (-6.6, 6.6), title=r"$\frac{x^2}{16}-\frac{y^2}{20}=1$：竖直焦点弦 $AB=10$，$AF_1=13$")
    asymptotes(ax, a, b, color=MUTED, lw=1.0)
    plot_hyperbola(ax, a, b, xr=(-9.3, 9.3), yr=(-6.4, 6.4), color=HYP)
    F1 = np.array([-c, 0.0]); F2 = np.array([c, 0.0]); A = np.array([c, 5.0]); B = np.array([c, -5.0])
    ax.plot([c, c], [-5, 5], color=ACC, lw=1.8)
    ax.plot([-c, c, c], [0, 0, 5], color=GREEN, lw=1.3, ls="--")
    dashed_seg(ax, F1, A, color=GREEN, lw=1.4, ls="--")
    point(ax, *F1, r"$F_1(-6,0)$", color=ACC, offset=(-4, 8), ha="right")
    point(ax, *F2, r"$F_2(6,0)$", color=ACC, offset=(4, 8))
    point(ax, *A, r"$A(6,5)$", color=INK, offset=(5, 3))
    point(ax, *B, r"$B(6,-5)$", color=INK, offset=(5, -7), va="top")
    ax.annotate("13", xy=(0, 3.1), fontsize=10, color=GREEN, rotation=-22,
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))
    ax.annotate("5", xy=(6.22, 2.5), fontsize=10, color=ACC)
    ax.annotate("12", xy=(0, -0.45), fontsize=10, color=GREEN, ha="center")
    ax.annotate(r"$a=4,\ c=6,\ e=\frac{3}{2}$", xy=(-9.0, -5.9), fontsize=9.5, color=INK,
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q13.png")


def q14():
    fig, axes = new_fig(ncols=2, width=10.2, height=5.2, wspace=0.13)
    A = np.array([0.0, 3.0]); P = np.array([3.0, 1.5])
    for idx, (B, title, color) in enumerate([
        (np.array([-3.0, -1.5]), r"$l:x-2y=0$，$B\left(-3,-\frac{3}{2}\right)$", FILL_ROSE),
        (np.array([0.0, -3.0]), r"$l:3x-2y-6=0$，$B(0,-3)$", FILL_TEAL),
    ]):
        ax = setup_ax(axes[idx], (-4.3, 4.3), (-3.7, 3.9), title=title)
        plot_ellipse(ax, np.sqrt(12), 3.0, color=ELL)
        plot_line(ax, P, B, color=ACC, lw=1.7)
        shade_poly(ax, [A, B, P], color=color, alpha=0.6)
        dashed_seg(ax, A, B, color=MUTED, lw=1.1, ls="--")
        dashed_seg(ax, A, P, color=MUTED, lw=1.1, ls="--")
        point(ax, *A, r"$A(0,3)$", color=INK, offset=(-5, 2), ha="right")
        point(ax, *P, r"$P\left(3,\frac{3}{2}\right)$", color=INK, offset=(5, 3))
        point(ax, *B, r"$B$", color=INK, offset=(-5, -7) if idx == 0 else (6, -2), ha="right" if idx == 0 else "left", va="top")
        ax.annotate(r"$S_{\triangle ABP}=9$", xy=(-3.9, -3.25), fontsize=9.2, color=INK,
                    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q14.png")


def q15():
    fig, ax = new_fig(width=8.4, height=4.9)
    setup_ax(ax, (-4.7, 4.7), (-0.9, 4.7), title=r"上半圆 $x^2+y^2=16\ (y>0)$ 与中点 $M$ 的轨迹（上半椭圆）")
    t = np.linspace(0, np.pi, 500)
    ax.plot(4 * np.cos(t), 4 * np.sin(t), color=HYP, lw=1.8, ls="--", label=r"$C:x^2+y^2=16\ (y>0)$")
    ax.plot(4 * np.cos(t), 2 * np.sin(t), color=ELL, lw=2.3, label=r"$M:\frac{x^2}{16}+\frac{y^2}{4}=1\ (y>0)$")
    th = np.pi / 3
    P = np.array([4 * np.cos(th), 4 * np.sin(th)]); Pp = np.array([4 * np.cos(th), 0.0]); M = np.array([4 * np.cos(th), 2 * np.sin(th)])
    dashed_seg(ax, P, Pp, color=MUTED, lw=1.2, ls=(0, (4, 3)))
    point(ax, *P, r"$P$", color=HYP, offset=(5, 3))
    point(ax, *Pp, r"$P'$", color=MUTED, offset=(5, -9), va="top")
    point(ax, *M, r"$M$", color=ELL, offset=(-5, 3), ha="right")
    ax.annotate("", xy=M, xytext=P, arrowprops=dict(arrowstyle="-|>", color=ACC, lw=1.2, shrinkA=3, shrinkB=3))
    ax.annotate("", xy=M, xytext=Pp, arrowprops=dict(arrowstyle="-|>", color=ACC, lw=1.2, shrinkA=3, shrinkB=3))
    leg = ax.legend(loc="upper right", fontsize=8.6, frameon=True, facecolor="white", edgecolor="none", framealpha=0.9)
    save(fig, OUT / "q15.png")


def q16():
    fig, ax = new_fig(width=8.6, height=5.2)
    setup_ax(ax, (-1.9, 4.9), (-0.7, 5.5), title=r"$P,A,B$ 共线：$P(4,4)$，$B(-1,4)$，切线长 $|PQ|=\sqrt{15}$")
    plot_parabola(ax, 2, "right", trange=(-0.8, 2.35), color=PAR)
    ax.plot([-1, -1], [-0.6, 5.3], color=HYP, lw=1.3, ls=(0, (5, 3)))
    A = np.array([0.0, 4.0]); th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(A[0] + np.cos(th), A[1] + np.sin(th), color=PURPLE, lw=1.8)
    P = np.array([4.0, 4.0]); B = np.array([-1.0, 4.0]); F = np.array([1.0, 0.0])
    Q = np.array([0.25, 4 - np.sqrt(15) / 4])
    plot_line(ax, P, Q, color=ACC, lw=1.6)
    dashed_seg(ax, A, Q, color=PURPLE, lw=1.2)
    right_angle(ax, Q, P, A, size=0.22, color=PURPLE)
    dashed_seg(ax, A, P, color=MUTED, lw=1.0, ls="--")
    ax.plot([-1, 4], [4, 4], color=MUTED, lw=0.9, ls=":")
    point(ax, *A, "$A(0,4)$", color=PURPLE, offset=(-5, 6), ha="right")
    point(ax, *P, "$P(4,4)$", color=INK, offset=(5, 3))
    point(ax, *B, "$B(-1,4)$", color=HYP, offset=(-5, 2), ha="right")
    point(ax, *Q, "$Q$", color=ACC, offset=(5, -2))
    point(ax, *F, "$F(1,0)$", color=GREEN, offset=(5, -8), va="top")
    ax.annotate(r"$|PA|=4,\ r=1\Rightarrow |PQ|=\sqrt{4^2-1}=\sqrt{15}$", xy=(-1.7, 5.2), fontsize=8.8, color=INK,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q16.png")


def q17():
    fig, ax = new_fig(width=7.6, height=6.4)
    setup_ax(ax, (-6.8, 7.2), (-6.8, 6.8), title=r"$k=\frac{1}{2}$：等轴双曲线 $x^2-y^2=9$ 上的递推构造")
    asymptotes(ax, 3, 3, color=MUTED, lw=1.0)
    plot_hyperbola(ax, 3, 3, xr=(-6.7, 7.1), yr=(-6.7, 6.7), color=HYP)
    P1 = np.array([5.0, 4.0]); Q1 = np.array([-3.0, 0.0]); P2 = np.array([3.0, 0.0]); Q2 = np.array([-5.0, -4.0]); P3 = np.array([5.0, -4.0])
    shade_poly(ax, [P1, P2, P3], color=FILL_TEAL, alpha=0.55)
    plot_line(ax, P1, Q1, color=ACC, lw=1.5, extend=0.06, xlim=(-6.8, 7.2), ylim=(-6.8, 6.8))
    plot_line(ax, P2, Q2, color=ACC, lw=1.5, extend=0.06, xlim=(-6.8, 7.2), ylim=(-6.8, 6.8))
    ax.plot([P1[0], P2[0], P3[0]], [P1[1], P2[1], P3[1]], color=GREEN, lw=1.5)
    ax.plot([P2[0], P3[0]], [P2[1], P3[1]], color=GREEN, lw=1.5)
    point(ax, *P1, r"$P_1(5,4)$", color=INK, offset=(5, 3))
    point(ax, *P2, r"$P_2(3,0)$", color=INK, offset=(5, 5))
    point(ax, *P3, r"$P_3(5,-4)$", color=INK, offset=(5, -5), va="top")
    point(ax, *Q1, r"$Q_1(-3,0)$", color=ACC, offset=(-5, 5), ha="right")
    point(ax, *Q2, r"$Q_2(-5,-4)$", color=ACC, offset=(-5, -5), ha="right", va="top")
    ax.annotate(r"$S_1=\frac{1}{2}\cdot 8\cdot 2=8$", xy=(-6.5, 6.1), fontsize=9.2, color=INK,
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#E5E7EB", alpha=0.95))
    ax.annotate(r"$u_n=x_n-y_n=3^{\,n-1}$", xy=(1.3, -6.3), fontsize=9.2, color=TEAL if False else HYP,
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q17.png")


def q18():
    fig, ax = new_fig(width=8.6, height=5.2)
    a, b, c = 2.0, 2 * np.sqrt(3), 4.0
    setup_ax(ax, (-8.8, 8.8), (-6.3, 6.8), title=r"焦点在 $y$ 轴：$\frac{y^2}{4}-\frac{x^2}{12}=1$，$P(-6,4)$")
    for s in (1, -1):
        xs = np.array([-8.7, 8.7]); ys = s * a / b * xs
        mask = (ys > -6.4) & (ys < 6.8)
        ax.plot(xs[mask], ys[mask], color=MUTED, lw=1.0, ls=(0, (6, 4)))
    plot_hyperbola(ax, a, b, orient="vertical", xr=(-8.7, 8.7), yr=(-6.3, 6.7), color=HYP)
    F1 = np.array([0.0, c]); F2 = np.array([0.0, -c]); P = np.array([-6.0, 4.0])
    dashed_seg(ax, P, F1, color=GREEN, lw=1.5, ls="-")
    dashed_seg(ax, P, F2, color=ACC, lw=1.5, ls="--")
    point(ax, *F1, r"$F_1(0,4)$", color=ACC, offset=(5, 3))
    point(ax, *F2, r"$F_2(0,-4)$", color=ACC, offset=(5, -5), va="top")
    point(ax, *P, r"$P(-6,4)$", color=INK, offset=(-5, 3), ha="right")
    ax.annotate("6", xy=(-3.0, 4.25), fontsize=10, color=GREEN, ha="center")
    ax.annotate("10", xy=(-3.35, -0.3), fontsize=10, color=ACC)
    ax.annotate(r"$2a=10-6=4,\ a=2,\ c=4,\ e=2$", xy=(-8.5, -5.9), fontsize=9.3, color=INK,
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#E5E7EB", alpha=0.95))
    save(fig, OUT / "q18.png")


def q19():
    fig, ax = new_fig(width=8.8, height=5.2)
    setup_ax(ax, (-2.7, 4.8), (-2.25, 2.35), title=r"过 $P(4,0)$ 的直线交椭圆于 $A,B$，证明 $Q$ 与 $A$ 等高")
    plot_ellipse(ax, 2, np.sqrt(3), color=ELL)
    F = np.array([1.0, 0.0]); P = np.array([4.0, 0.0]); N = np.array([2.5, 0.0]); M = np.array([1.0, 1.5])
    A = np.array([13 / 7, 9 / 14]); B = np.array([-1.0, 1.5]); Q = np.array([1.0, 9 / 14])
    plot_line(ax, P, B, color=ACC, lw=1.5, extend=0.05, xlim=(-2.7, 4.8), ylim=(-2.25, 2.35))
    plot_line(ax, N, B, color=CYAN, lw=1.5, extend=0.04, xlim=(-2.7, 4.8), ylim=(-2.25, 2.35))
    ax.plot([1, 1], [-0.3, 1.85], color=PURPLE, lw=1.3, ls=(0, (5, 3)))
    dashed_seg(ax, A, Q, color=GREEN, lw=1.6, ls="--")
    point(ax, *A, r"$A\left(\frac{13}{7},\frac{9}{14}\right)$", color=INK, offset=(5, 3), fs=8.8)
    point(ax, *B, r"$B\left(-1,\frac{3}{2}\right)$", color=INK, offset=(-5, 3), ha="right", fs=8.8)
    point(ax, *Q, r"$Q\left(1,\frac{9}{14}\right)$", color=GREEN, offset=(5, -6), va="top", fs=8.8)
    point(ax, *F, "$F$", color=ACC, offset=(-4, -10), ha="right", va="top")
    point(ax, *P, "$P(4,0)$", color=ACC, offset=(4, -9), va="top")
    point(ax, *N, "$N$", color=CYAN, offset=(4, -10), va="top")
    point(ax, *M, r"$M\left(1,\frac{3}{2}\right)$", color=PURPLE, offset=(5, 2), fs=8.8)
    ax.annotate(r"$AQ\parallel x$ 轴", xy=(-1.15, 1.98), fontsize=9.2, color=GREEN,
                bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.9))
    save(fig, OUT / "q19.png")


if __name__ == "__main__":
    q13(); q14(); q15(); q16(); q17(); q18(); q19()
    print("2024 figures done")
