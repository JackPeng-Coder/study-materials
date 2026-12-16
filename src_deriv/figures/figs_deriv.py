# -*- coding: utf-8 -*-
"""Precise figures for the function-and-derivative book (q01-q50, a1-a4)."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import figlib as fl
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

OUT = ROOT / "assets_deriv" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

INK, MUTED, GRID, FRAME = fl.INK, fl.MUTED, fl.GRID, fl.FRAME
TEAL, CORAL, BLUE, AMBER, PURPLE, GREEN = "#0F766E", "#C8553D", "#3B5BDB", "#D97706", "#7C3AED", "#15803D"
LIGHT_TEAL, LIGHT_AMBER, LIGHT_BLUE = "#CCFBF1", "#FEF3C7", "#DBEAFE"


def ax_style(ax, xlim, ylim, title=None, xlabel="$x$", ylabel="$y$"):
    fl.setup_ax(ax, xlim, ylim, title=title, equal=False, grid=True, ticks=True, axis_labels=False)
    ax.set_xlabel(xlabel, fontsize=9.5, color=MUTED, labelpad=2)
    ax.set_ylabel(ylabel, fontsize=9.5, color=MUTED, labelpad=2)
    return ax


def plot(ax, f, xr, color=CORAL, lw=2.4, ls="-", n=900, label=None, zorder=4, alpha=1.0):
    x = np.linspace(xr[0], xr[1], n)
    y = f(x)
    ax.plot(x, y, color=color, lw=lw, ls=ls, label=label, zorder=zorder, alpha=alpha, solid_capstyle="round")
    return x, y


def hline(ax, y, xr=None, color=AMBER, lw=1.4, ls=(0, (5, 4)), label=None):
    xl = ax.get_xlim() if xr is None else xr
    ax.plot(xl, [y, y], color=color, lw=lw, ls=ls, label=label, zorder=2)


def vline(ax, x, color=MUTED, lw=1.2, ls=(0, (4, 4))):
    yl = ax.get_ylim()
    ax.plot([x, x], yl, color=color, lw=lw, ls=ls, zorder=1)


def pt(ax, x, y, label=None, color=INK, offset=(6, 7), fs=9.2, size=34):
    fl.point(ax, x, y, label=label, color=color, offset=offset, size=size, fs=fs)


def legend(ax, loc="upper right", ncol=1, fs=8.4):
    ax.legend(loc=loc, ncol=ncol, fontsize=fs, frameon=True, facecolor="white", edgecolor="none", framealpha=0.9, handlelength=1.7)


def root(f, a, b):
    return brentq(f, a, b, xtol=1e-12, rtol=1e-12)


# ------------------------------------------------------------------ 2026
def q01():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (0, 4.2), (-1.5, 18), r"曲线 $y=5x+8\ln x$ 与切线 $y=13x-8$")
    plot(ax, lambda x: 5*x + 8*np.log(x), (0.08, 4.0), CORAL, label=r"$y=5x+8\ln x$")
    plot(ax, lambda x: 13*x - 8, (0.0, 2.1), AMBER, lw=2.0, ls="-", label=r"切线 $y=13x-8$")
    pt(ax, 1, 5, r"$(1,5)$", color=RED if False else CORAL, offset=(8, -14))
    ax.scatter([1], [0], s=18, color=FRAME, zorder=5)
    vline(ax, 1, color=FRAME, lw=0.9, ls=":")
    hline(ax, 5, color=FRAME, lw=0.9, ls=":")
    legend(ax, "upper left")
    fl.save(fig, OUT / "q01.png", dpi=200)


def q02():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-5, 4), (-0.15, 1.65), r"$a=1$ 时 $f(x)=\frac{x+2}{e^x+1}$：最大值 $f(0)=1$")
    plot(ax, lambda x: (x+2)/(np.exp(x)+1), (-5, 4), CORAL, label=r"$f(x)=\frac{x+2}{e^x+1}$")
    hline(ax, 1, color=AMBER, label=r"$y=1$")
    vline(ax, 0, color=FRAME, lw=0.9, ls=":")
    pt(ax, 0, 1, r"$(0,1)$", color=CORAL, offset=(8, 8))
    plot(ax, lambda x: x + 2, (-2.5, 1.5), BLUE, lw=0.0)
    legend(ax, "lower right")
    fl.save(fig, OUT / "q02.png", dpi=200)


def q03():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-3.2, 5.2), (-0.5, 15), r"$g(x)=2^x+2^{2-x}$ 与水平线 $y=m$")
    plot(ax, lambda x: 2**x + 2**(2-x), (-3, 5), CORAL, label=r"$g(x)=2^x+2^{2-x}$")
    hline(ax, 4, color=AMBER, label=r"$y=4$（一个交点）")
    hline(ax, 8, color=BLUE, ls="-", lw=1.5, label=r"$y=8$（两个交点）")
    pt(ax, 1, 4, r"$(1,4)$", color=CORAL, offset=(-8, 10))
    vline(ax, 1, color=FRAME, lw=0.9, ls=":")
    legend(ax, "upper right")
    fl.save(fig, OUT / "q03.png", dpi=200)


def q04():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-2.2, 1.3), (-0.2, 9.5), r"$y=e^x+x+4$ 在 $(0,5)$ 处的切线 $y=2x+5$")
    plot(ax, lambda x: np.exp(x)+x+4, (-2.2, 1.15), CORAL, label=r"$y=e^x+x+4$")
    plot(ax, lambda x: 2*x+5, (-2.2, 1.3), AMBER, lw=2.0, label=r"$y=2x+5$")
    pt(ax, 0, 5, r"$(0,5)$", color=CORAL, offset=(8, 7))
    legend(ax, "upper left")
    fl.save(fig, OUT / "q04.png", dpi=200)


def q05():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-2.8, 2.5), (-8, 12), r"奇函数 $f(x)$：负半轴在 $x=-1$ 处取极大值 $2e-2$")
    def f(x):
        x = np.asarray(x, float)
        return np.where(x > 0, (x**2-3)*np.exp(x)+2, np.where(x < 0, -(x**2-3)*np.exp(-x)-2, 0.0))
    plot(ax, f, (-2.8, 2.1), CORAL, label=r"$y=f(x)$")
    hline(ax, 2, color=AMBER, label=r"$y=2$")
    pt(ax, -1, 2*np.e-2, r"$(-1,2e-2)$", color=GREEN, offset=(8, 8))
    pt(ax, np.sqrt(3), 2, r"$(\sqrt{3},2)$", color=BLUE, offset=(-62, 8))
    pt(ax, 0, 0, r"$O$", color=INK, offset=(-12, -12))
    legend(ax, "lower right")
    fl.save(fig, OUT / "q05.png", dpi=200)


def q06():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-0.7, 3.1), (-5.2, 2.2), r"$a=2$ 时 $f(x)=(x-1)(x-2)^2$：$x=2$ 为极小值点")
    plot(ax, lambda x: (x-1)*(x-2)**2, (-0.55, 3.0), CORAL, label=r"$f(x)=(x-1)(x-2)^2$")
    pt(ax, 2, 0, r"$(2,0)$", color=GREEN, offset=(8, 8))
    pt(ax, 0, -4, r"$f(0)=-4$", color=BLUE, offset=(6, -16))
    ax.axhline(0, color=FRAME, lw=0.8, zorder=1)
    legend(ax, "upper left")
    fl.save(fig, OUT / "q06.png", dpi=200)


def q07():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-1.25, 1.2), (-2.2, 4.3), r"$f(x)=\frac{e^x+2\sin x}{1+x^2}$ 在 $(0,1)$ 处的切线 $y=3x+1$")
    plot(ax, lambda x: (np.exp(x)+2*np.sin(x))/(1+x**2), (-1.25, 1.2), CORAL, label=r"$y=f(x)$")
    plot(ax, lambda x: 3*x+1, (-1.05, 1.05), AMBER, lw=2.0, label=r"$y=3x+1$")
    ax.fill([-1/3, 0, 0], [0, 1, 0], color=LIGHT_AMBER, alpha=0.8, zorder=0)
    ax.plot([-1/3, 0, 0, -1/3], [0, 0, 1, 0], color=AMBER, lw=1.0, ls="--", zorder=2)
    pt(ax, 0, 1, r"$(0,1)$", color=CORAL, offset=(8, 6))
    pt(ax, -1/3, 0, r"$(-\frac{1}{3},0)$", color=AMBER, offset=(-18, -16), fs=8.5)
    legend(ax, "upper right")
    fl.save(fig, OUT / "q07.png", dpi=200)


def q08():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (0, 3.0), (-3.6, 6.2), r"$\varphi(x)=x^3+x^2-5x+1\ (x>0)$ 与水平线 $y=a$")
    plot(ax, lambda x: x**3+x**2-5*x+1, (0.001, 2.7), CORAL, label=r"$a=\varphi(x)$")
    hline(ax, -2, color=GREEN, label=r"$a=-2$（一个交点）")
    hline(ax, 0.2, color=BLUE, ls="-", lw=1.5, label=r"$-2<a<1$（两个交点）")
    hline(ax, 1, color=MUTED, lw=1.1, label=r"$a=1$（一个交点）")
    pt(ax, 1, -2, r"$(1,-2)$", color=CORAL, offset=(-8, -18))
    ax.scatter([0], [1], s=42, facecolors="white", edgecolors=CORAL, linewidths=1.5, zorder=8)
    legend(ax, "upper left", fs=8.0)
    fl.save(fig, OUT / "q08.png", dpi=200)


def q09():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-1.4, 1.5), (-0.4, 5.4), r"边界情形 $a=-1$：两段在 $x=0$ 处衔接为 $1$，整体递增")
    def f(x):
        x = np.asarray(x, float)
        return np.where(x < 0, -x**2+2*x+1, np.exp(x)+np.log(x+1))
    plot(ax, f, (-1.4, -0.001), TEAL, label=r"$-x^2+2x+1\ (x<0)$")
    plot(ax, f, (0.0, 1.45), CORAL, label=r"$e^x+\ln(x+1)\ (x\geq0)$")
    pt(ax, 0, 1, r"$(0,1)$", color=INK, offset=(8, 8))
    ax.scatter([0], [1], s=34, color=INK, zorder=8)
    legend(ax, "upper left")
    fl.save(fig, OUT / "q09.png", dpi=200)


def q10():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-1.6, 4.3), (-6, 8), r"$f(x)=(x-1)^2(x-4)$：极大值 $0$，极小值 $-4$，对称中心 $(2,-2)$")
    plot(ax, lambda x: (x-1)**2*(x-4), (-1.45, 4.2), CORAL, label=r"$y=f(x)$")
    pt(ax, 1, 0, r"极大 $(1,0)$", color=GREEN, offset=(4, 10))
    pt(ax, 3, -4, r"极小 $(3,-4)$", color=BLUE, offset=(-18, -18))
    pt(ax, 2, -2, r"中心 $(2,-2)$", color=PURPLE, offset=(8, 6), fs=8.6)
    ax.scatter([2], [-2], marker="+", s=80, color=PURPLE, zorder=8)
    legend(ax, "upper left")
    fl.save(fig, OUT / "q10.png", dpi=200)


def q11():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-1.25, 1.15), (-0.4, 4.4), r"公切线 $y=2x+1$：切 $y=e^x+x$ 于 $(0,1)$，切 $y=\ln(x+1)+\ln2$ 于 $(-\frac{1}{2},\ln2)$")
    plot(ax, lambda x: np.exp(x)+x, (-1.25, 1.05), CORAL, label=r"$y=e^x+x$")
    plot(ax, lambda x: np.log(x+1)+np.log(2), (-0.9, 1.15), TEAL, label=r"$y=\ln(x+1)+\ln2$")
    plot(ax, lambda x: 2*x+1, (-1.1, 1.1), AMBER, lw=2.0, label=r"$y=2x+1$")
    pt(ax, 0, 1, r"$(0,1)$", color=CORAL, offset=(8, 7))
    pt(ax, -0.5, np.log(2), r"$(-\frac{1}{2},\ln2)$", color=TEAL, offset=(-12, 10), fs=8.6)
    legend(ax, "upper left")
    fl.save(fig, OUT / "q11.png", dpi=200)


def q12():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-1.15, 1.15), (-6.2, 6.5), r"$a=2$ 时两曲线恰交于 $(0,1)$：$h(x)=2x^2+1-\cos x\geq0$")
    plot(ax, lambda x: 2*(x+1)**2-1, (-1.1, 1.05), CORAL, label=r"$f(x)=2(x+1)^2-1$")
    plot(ax, lambda x: np.cos(x)+4*x, (-1.1, 1.1), TEAL, label=r"$g(x)=\cos x+4x$")
    pt(ax, 0, 1, r"$(0,1)$", color=INK, offset=(8, 8))
    legend(ax, "upper left")
    fl.save(fig, OUT / "q12.png", dpi=200)


def q13():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-0.48, 3.2), (-0.5, 4.8), r"$f(x)=(x-\frac{1}{2})\ln(x+\frac{1}{2})\geq0$：零点为 $x=\frac{1}{2}$")
    plot(ax, lambda x: (x-0.5)*np.log(x+0.5), (-0.46, 3.1), CORAL, label=r"$f(x)=(x-\frac{1}{2})\ln(x+\frac{1}{2})$")
    pt(ax, 0.5, 0, r"$(\frac{1}{2},0)$", color=GREEN, offset=(6, 10))
    ax.axhline(0, color=FRAME, lw=0.8, zorder=1)
    legend(ax, "upper left")
    fl.save(fig, OUT / "q13.png", dpi=200)


def q14():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-0.8, 2.8), (-8.2, 4.0), r"$a=2$ 时 $f(x)=2x^3-6x^2+1$：极大 $(0,1)$，极小 $(2,-7)$，中心 $(1,-3)$")
    plot(ax, lambda x: 2*x**3-6*x**2+1, (-0.7, 2.75), CORAL, label=r"$y=f(x)$")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    pt(ax, 0, 1, r"极大 $(0,1)$", color=GREEN, offset=(6, 8))
    pt(ax, 2, -7, r"极小 $(2,-7)$", color=BLUE, offset=(-12, -18))
    pt(ax, 1, -3, r"中心 $(1,-3)$", color=PURPLE, offset=(8, 6), fs=8.6)
    legend(ax, "upper right")
    fl.save(fig, OUT / "q14.png", dpi=200)


def q15():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-2.4, 2.4), (-6.5, 8.2), r"$a=-4$ 时 $f(x)=x^3-4x+2$：极大值 $>0$，极小值 $<0$，有三个零点")
    plot(ax, lambda x: x**3-4*x+2, (-2.3, 2.35), CORAL, label=r"$y=f(x)$")
    m = 2/np.sqrt(3)
    pt(ax, -m, 2*m**3+2, r"极大 $>0$", color=GREEN, offset=(6, 8))
    pt(ax, m, 2-2*m**3, r"极小 $<0$", color=BLUE, offset=(-10, -18))
    for r in [-2.2143, 0.5392, 1.6751]:
        ax.scatter([r], [0], s=26, color=AMBER, zorder=8)
    legend(ax, "upper left")
    fl.save(fig, OUT / "q15.png", dpi=200)


def q16():
    a0 = (np.sqrt(5)-1)/2
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.22)
    ax = axs[0]; ax_style(ax, (-1.0, 3.5), (-0.25, 0.55), r"左：边界 $a=\frac{\sqrt{5}-1}{2}$ 的导数 $f'(x)$")
    fp = lambda x: a0**x*np.log(a0) + (1+a0)**x*np.log(1+a0)
    plot(ax, fp, (-1, 3.5), TEAL, label=r"$f'(x)$")
    hline(ax, 0, color=FRAME, lw=0.9, ls="-")
    pt(ax, 0, 0, r"$f'(0^+)=0$", color=TEAL, offset=(-18, -16), fs=8.6)
    legend(ax, "upper left")
    ax = axs[1]; ax_style(ax, (-1.0, 4.0), (-0.5, 3.4), r"右：$f(x)=a^x+(1+a)^x$ 在不同 $a$ 下的形状")
    for a, c, lab in [(0.3, CORAL, r"$a=0.3$（不增）"), (a0, TEAL, r"$a=\frac{\sqrt{5}-1}{2}$"), (0.85, BLUE, r"$a=0.85$（递增）")]:
        plot(ax, lambda x, a=a: a**x + (1+a)**x, (-1, 4), c, lw=2.0, label=lab)
    legend(ax, "upper left", fs=7.8)
    fl.save(fig, OUT / "q16.png", dpi=200)


def q17():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-0.85, 2.6), (-0.3, 5.8), r"$y=\frac{e^x}{x+1}$ 在 $(1,\frac{e}{2})$ 处的切线 $y=\frac{e}{4}(x+1)$")
    plot(ax, lambda x: np.exp(x)/(x+1), (-0.82, 2.55), CORAL, label=r"$y=\frac{e^x}{x+1}$")
    plot(ax, lambda x: np.e/4*(x+1), (-0.85, 2.6), AMBER, lw=2.0, label=r"$y=\frac{e}{4}(x+1)$")
    pt(ax, 1, np.e/2, r"$(1,\frac{e}{2})$", color=CORAL, offset=(8, 8))
    legend(ax, "upper left")
    fl.save(fig, OUT / "q17.png", dpi=200)


def q18():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-0.25, 2.3), (-2.8, 2.0), r"$a=2$ 时 $f(x)=2x(x-2)$：对称轴 $x=1$，在 $(0,1)$ 上递减")
    plot(ax, lambda x: 2*x*(x-2), (-0.2, 2.2), CORAL, label=r"$f(x)=2x(x-2)$")
    ax.axvspan(0, 1, color=LIGHT_BLUE, alpha=0.7, zorder=0)
    vline(ax, 1, color=AMBER, lw=1.3, ls="--")
    ax.text(0.5, 1.2, "递减区间\n$(0,1)$", ha="center", va="center", fontsize=8.5, color=BLUE)
    pt(ax, 1, -2, r"顶点 $(1,-2)$", color=GREEN, offset=(8, 6), fs=8.6)
    ax.axhline(0, color=FRAME, lw=0.8, zorder=1)
    legend(ax, "upper right")
    fl.save(fig, OUT / "q18.png", dpi=200)


def q19():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (0.08, 2.6), (-0.8, 6.0), r"$a=\frac{1}{e}$ 时 $f(x)=e^{x-1}-\ln x$ 在 $[1,2]$ 上严格递增")
    plot(ax, lambda x: np.exp(x-1)-np.log(x), (0.1, 2.55), CORAL, label=r"$f(x)=e^{x-1}-\ln x$")
    ax.axvspan(1, 2, color=LIGHT_TEAL, alpha=0.65, zorder=0)
    pt(ax, 1, 1, r"$(1,1)$", color=GREEN, offset=(8, 6))
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    ax.text(1.5, 2.4, "递增区间 $(1,2)$", ha="center", fontsize=8.5, color=TEAL)
    legend(ax, "upper left")
    fl.save(fig, OUT / "q19.png", dpi=200)


def q20():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (0.25, 5.2), (-6.5, 6.5), r"取 $a=1,b=4,c=-1$：$f$ 在 $(0,+\infty)$ 上先增、再减、再增")
    f = lambda x: np.log(x)+4/x-1/x**2
    plot(ax, f, (0.28, 5.1), CORAL, label=r"$f(x)=\ln x+\frac{4}{x}-\frac{1}{x^2}$")
    x1, x2 = 2-np.sqrt(2), 2+np.sqrt(2)
    pt(ax, x1, f(x1), r"极大", color=GREEN, offset=(-4, 10), fs=8.6)
    pt(ax, x2, f(x2), r"极小", color=BLUE, offset=(6, -16), fs=8.6)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "upper right")
    fl.save(fig, OUT / "q20.png", dpi=200)


# ------------------------------------------------------------------ 2024
def q35():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (0.55, 2.5), (0.0, 4.4), r"$a=2$ 时 $f_2(x)=2(x-1)-\ln x+1$ 与 $y=e^{x-1}$：$x>1$ 时指数曲线在上方")
    plot(ax, lambda x: np.exp(x-1), (0.6, 2.5), TEAL, label=r"$y=e^{x-1}$")
    plot(ax, lambda x: 2*(x-1)-np.log(x)+1, (0.6, 2.5), CORAL, label=r"$f_2(x)=2(x-1)-\ln x+1$")
    pt(ax, 1, 1, r"$(1,1)$", color=INK, offset=(8, 8))
    vline(ax, 1, color=FRAME, lw=0.9, ls=":")
    legend(ax, "upper left")
    fl.save(fig, OUT / "q35.png", dpi=200)


def q36():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (-0.9, 1.7), (-2.5, 3.8), r"左：$a=-2$ 时 $f(x)=(1+2x)\ln(1+x)-x$")
    plot(ax, lambda x: (1+2*x)*np.log1p(x)-x, (-0.85, 1.65), CORAL, label=r"$a=-2$")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    pt(ax, 0, 0, r"极小 $(0,0)$", color=GREEN, offset=(8, 8), fs=8.6)
    legend(ax, "upper left")
    ax = axs[1]; ax_style(ax, (-0.02, 1.4), (-2.5, 1.2), r"右：$a=-\frac{1}{2}$ 可行，$a=1$ 在 $0$ 附近为负")
    plot(ax, lambda x: (1+0.5*x)*np.log1p(x)-x, (0.0, 1.35), TEAL, label=r"$a=-\frac{1}{2}\ (f\geq0)$")
    plot(ax, lambda x: (1-x)*np.log1p(x)-x, (0.0, 1.35), BLUE, lw=2.0, ls="--", label=r"$a=1\ (f<0)$")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    pt(ax, 0, 0, r"$O$", color=INK, offset=(-12, -12), fs=8.6)
    legend(ax, "lower left", fs=8.0)
    fl.save(fig, OUT / "q36.png", dpi=200)


def q37():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-0.96, 0.96), (-2.2, 2.2), r"$a=-2,b=-\frac{2}{3}$：$f(1+t)+2=\ln\frac{1+t}{1-t}-2t-\frac{2}{3}t^3$ 在 $t=0$ 两侧异号")
    f = lambda t: np.log((1+t)/(1-t))-2*t-(2/3)*t**3
    plot(ax, f, (-0.94, 0.94), CORAL, label=r"$f(1+t)+2$")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    vline(ax, 0, color=AMBER, lw=1.3, ls="--")
    pt(ax, 0, 0, r"$(t=0,\ x=1)$", color=GREEN, offset=(8, -16), fs=8.6)
    ax.text(-0.55, -1.5, r"$t<0:\ f+2<0$", fontsize=8.8, color=CORAL)
    ax.text(0.22, 1.5, r"$t>0:\ f+2>0$", fontsize=8.8, color=CORAL)
    legend(ax, "upper left")
    fl.save(fig, OUT / "q37.png", dpi=200)


# ------------------------------------------------------------------ 2023 small extra
def q39():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (0.12, 3.2), (-1.9, 1.3), r"左：$a=-1$ 时 $f(x)=(\frac{1}{x}-1)\ln(1+x)$ 与切线")
    f = lambda x: (1/x-1)*np.log1p(x)
    plot(ax, f, (0.13, 3.1), CORAL, label=r"$f(x)$")
    plot(ax, lambda x: -np.log(2)*(x-1), (0.13, 3.1), AMBER, lw=2.0, label=r"$y=-\ln2(x-1)$")
    pt(ax, 1, 0, r"$(1,0)$", color=INK, offset=(6, 10), fs=8.6)
    legend(ax, "lower left", fs=8.0)
    ax = axs[1]; ax_style(ax, (0.0, 3.2), (-0.15, 0.65), r"右：$a=\frac{1}{2}$ 时 $f'(x)>0\ (x>0)$")
    fp = lambda x: -np.log1p(x)/x**2 + (1/x+0.5)/(1+x)
    plot(ax, fp, (0.03, 3.15), TEAL, label=r"$f'(x)$（$a=\frac{1}{2}$）")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "upper right", fs=8.0)
    fl.save(fig, OUT / "q39.png", dpi=200)


def q40():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (-4.2, 3.2), (-1.0, 4.2), r"左：$a=\frac{1}{2}$ 时 $g(x)=f(1/x)$ 关于 $x=-\frac{1}{2}$ 对称")
    g = lambda x: (x+0.5)*np.log1p(1/x)
    plot(ax, g, (-4.1, -1.03), CORAL, label=r"$g(x)$")
    plot(ax, g, (0.28, 3.1), CORAL)
    vline(ax, -0.5, color=TEAL, lw=1.4, ls="--")
    ax.text(-3.6, 3.3, r"对称轴 $x=-\frac{1}{2}$", color=TEAL, fontsize=8.6)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "lower right", fs=8.0)
    ax = axs[1]; ax_style(ax, (0.0, 3.2), (-0.05, 0.58), r"右：$q(x)=\frac{(1+x)\ln(1+x)-x}{x^2}$ 从 $\frac{1}{2}$ 递减到 $0$")
    q = lambda x: ((1+x)*np.log1p(x)-x)/x**2
    plot(ax, q, (0.04, 3.15), BLUE, label=r"$q(x)$")
    hline(ax, 0.2, color=AMBER, label=r"$y=a$（$0<a<\frac{1}{2}$）")
    ax.scatter([0], [0.5], s=36, facecolors="white", edgecolors=BLUE, linewidths=1.4, zorder=8)
    ax.text(0.3, 0.52, r"极限 $\frac{1}{2}$", fontsize=8.2, color=BLUE)
    legend(ax, "upper right", fs=8.0)
    fl.save(fig, OUT / "q40.png", dpi=200)


# ------------------------------------------------------------------ 2022 small extra
def q23():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (0.22, 4.2), (-5.0, 1.2), r"$a=b=-2$ 时 $f(x)=-2\ln x-\frac{2}{x}$ 在 $x=1$ 处取最大值 $-2$")
    plot(ax, lambda x: -2*np.log(x)-2/x, (0.25, 4.1), CORAL, label=r"$f(x)=-2\ln x-\frac{2}{x}$")
    hline(ax, -2, color=AMBER, label=r"$y=-2$")
    pt(ax, 1, -2, r"$(1,-2)$", color=GREEN, offset=(8, 8))
    vline(ax, 2, color=FRAME, lw=0.9, ls=":")
    ax.text(2.05, -4.5, r"$x=2$", fontsize=8.5, color=MUTED)
    legend(ax, "lower right")
    fl.save(fig, OUT / "q23.png", dpi=200)


def q24():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (0.0, 0.36), (0.93, 1.012), r"左：$\cos x>1-\frac{x^2}{2}$，故 $b>a$")
    ax.plot(np.linspace(0, 0.35, 300), np.cos(np.linspace(0, 0.35, 300)), color=CORAL, lw=2.2, label=r"$\cos x$")
    ax.plot(np.linspace(0, 0.35, 300), 1-np.linspace(0, 0.35, 300)**2/2, color=TEAL, lw=2.0, label=r"$1-\frac{x^2}{2}$")
    x0 = 0.25
    pt(ax, x0, np.cos(x0), r"$b=\cos\frac{1}{4}$", color=CORAL, offset=(-58, 8), fs=8.5)
    pt(ax, x0, 1-x0**2/2, r"$a=\frac{31}{32}$", color=TEAL, offset=(-62, -15), fs=8.5)
    vline(ax, x0, color=FRAME, lw=0.9, ls=":")
    legend(ax, "lower left", fs=8.2)
    ax = axs[1]; ax_style(ax, (0.0, 0.45), (0.0, 0.55), r"右：$\tan x>x$，故 $c=4\sin\frac{1}{4}>\cos\frac{1}{4}=b$")
    x = np.linspace(0, 0.44, 300)
    ax.plot(x, np.tan(x), color=BLUE, lw=2.2, label=r"$\tan x$")
    ax.plot(x, x, color=AMBER, lw=2.0, label=r"$y=x$")
    pt(ax, 0.25, np.tan(0.25), r"$\tan\frac{1}{4}>\frac{1}{4}$", color=BLUE, offset=(-30, -22), fs=8.4)
    vline(ax, 0.25, color=FRAME, lw=0.9, ls=":")
    legend(ax, "upper left", fs=8.2)
    fl.save(fig, OUT / "q24.png", dpi=200)


def q25():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (0.0, 0.32), (0.0, 0.17), r"取 $x=0.1$：比较 $xe^x$、$\frac{x}{1-x}$ 与 $-\ln(1-x)$")
    x = np.linspace(0.001, 0.32, 500)
    ax.plot(x, x*np.exp(x), color=CORAL, lw=2.2, label=r"$y=xe^x$")
    ax.plot(x, x/(1-x), color=TEAL, lw=2.2, label=r"$y=\frac{x}{1-x}$")
    ax.plot(x, -np.log(1-x), color=BLUE, lw=2.0, ls="--", label=r"$y=-\ln(1-x)$")
    x0 = 0.1
    pt(ax, x0, x0*np.exp(x0), r"$a$", color=CORAL, offset=(-14, 7), fs=9.5)
    pt(ax, x0, x0/(1-x0), r"$b$", color=TEAL, offset=(5, 7), fs=9.5)
    pt(ax, x0, -np.log(1-x0), r"$c$", color=BLUE, offset=(-15, -17), fs=9.5)
    vline(ax, x0, color=FRAME, lw=0.9, ls=":")
    legend(ax, "upper left", fs=8.2, ncol=3)
    fl.save(fig, OUT / "q25.png", dpi=200)


def q26():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-2.1, 2.1), (-4.2, 5.0), r"$f(x)=x^3-x+1$：两个极值点，但极小值仍大于 $0$，只有一个零点")
    f = lambda x: x**3-x+1
    plot(ax, f, (-2.05, 2.05), CORAL, label=r"$y=f(x)$")
    m = 1/np.sqrt(3)
    pt(ax, -m, f(-m), r"极大 $1+\frac{2}{3\sqrt{3}}$", color=GREEN, offset=(2, 8), fs=8.2)
    pt(ax, m, f(m), r"极小 $1-\frac{2}{3\sqrt{3}}>0$", color=BLUE, offset=(-42, 11), fs=8.0)
    pt(ax, 0, 1, r"中心 $(0,1)$", color=PURPLE, offset=(8, 6), fs=8.5)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "upper left")
    fl.save(fig, OUT / "q26.png", dpi=200)


def q27():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-1.2, 4.8), (-0.4, 2.7), r"模型函数 $f(x)=\cos\pi(x-\frac{3}{2})+1$：关于 $x=\frac{3}{2}$ 对称，$g=f'$ 关于 $x=2$ 对称")
    f = lambda x: np.cos(np.pi*(x-1.5))+1
    plot(ax, f, (-1.1, 4.7), CORAL, label=r"$f(x)$")
    vline(ax, 1.5, color=TEAL, lw=1.3, ls="--")
    vline(ax, 2.0, color=BLUE, lw=1.2, ls=":")
    ax.text(1.52, 2.5, r"$x=\frac{3}{2}$", color=TEAL, fontsize=8.4)
    ax.text(2.05, 2.5, r"$x=2$", color=BLUE, fontsize=8.4)
    pt(ax, -1, f(-1), r"$f(-1)$", color=GREEN, offset=(-10, 8), fs=8.2)
    pt(ax, 4, f(4), r"$f(4)$", color=GREEN, offset=(4, 8), fs=8.2)
    ax.scatter([-1, 4], [f(-1), f(4)], s=38, color=GREEN, zorder=8)
    legend(ax, "lower left")
    fl.save(fig, OUT / "q27.png", dpi=200)


def q28():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-3.2, 1.4), (-3.0, 7.0), r"$a=1$ 时 $y=(x+1)e^x$ 有两条过原点的切线（切点 $t=\frac{-1\pm\sqrt{5}}{2}$）")
    plot(ax, lambda x: (x+1)*np.exp(x), (-3.1, 1.25), CORAL, label=r"$y=(x+1)e^x$")
    t1, t2 = (-1+np.sqrt(5))/2, (-1-np.sqrt(5))/2
    k1, k2 = (t1+2)*np.exp(t1), (t2+2)*np.exp(t2)
    plot(ax, lambda x: k1*x, (-1.2, 1.35), AMBER, lw=1.9, label=r"切线1")
    plot(ax, lambda x: k2*x, (-3.1, 3.0), TEAL, lw=1.9, label=r"切线2")
    pt(ax, t1, (t1+1)*np.exp(t1), r"$t_1$", color=CORAL, offset=(4, 8), fs=8.6)
    pt(ax, t2, (t2+1)*np.exp(t2), r"$t_2$", color=CORAL, offset=(-22, 6), fs=8.6)
    pt(ax, 0, 0, r"$O$", color=INK, offset=(-12, -13), fs=8.6)
    legend(ax, "upper left", fs=7.8)
    fl.save(fig, OUT / "q28.png", dpi=200)


def q29():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-5.5, 5.5), (-2.8, 2.8), r"$y=\ln|x|$ 过原点的两条切线：$y=\pm\frac{x}{e}$")
    xr = np.linspace(0.18, 5.3, 500)
    ax.plot(xr, np.log(xr), color=CORAL, lw=2.3, label=r"$y=\ln|x|$")
    ax.plot(-xr, np.log(xr), color=CORAL, lw=2.3)
    plot(ax, lambda x: x/np.e, (-5.3, 5.3), AMBER, lw=1.9, label=r"$y=\frac{x}{e}$")
    plot(ax, lambda x: -x/np.e, (-5.3, 5.3), TEAL, lw=1.9, label=r"$y=-\frac{x}{e}$")
    pt(ax, np.e, 1, r"$(e,1)$", color=CORAL, offset=(6, 8), fs=8.4)
    pt(ax, -np.e, 1, r"$(-e,1)$", color=CORAL, offset=(-42, 8), fs=8.4)
    legend(ax, "lower right", fs=8.0)
    fl.save(fig, OUT / "q29.png", dpi=200)


def q30():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-3.0, 2.6), (-0.5, 2.6), r"第(1)问：$f(x)=2^x\ (x<0)$，$f(x)=1-x\ (x\geq0)$；$f(-1)=\frac{1}{2}$")
    def f(x):
        x = np.asarray(x, float)
        return np.where(x < 0, 2**x, 1-x)
    plot(ax, f, (-2.9, -0.001), TEAL, label=r"$2^x$")
    plot(ax, f, (0.0, 2.4), CORAL, label=r"$1-x$")
    hline(ax, 0.5, color=AMBER, label=r"$y=\frac{1}{2}$")
    ax.axvspan(-1, 0.5, color=LIGHT_AMBER, alpha=0.65, zorder=0)
    pt(ax, -1, 0.5, r"$(-1,\frac{1}{2})$", color=GREEN, offset=(-28, 8), fs=8.6)
    pt(ax, 0.5, 0.5, r"$(\frac{1}{2},\frac{1}{2})$", color=GREEN, offset=(2, 8), fs=8.6)
    legend(ax, "upper right")
    fl.save(fig, OUT / "q30.png", dpi=200)


def q31():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (-2.1, 2.2), (-4.5, 9.5), r"左：$f(x)=xe^x-3x+1$ 与切线 $y=-2x+1$")
    f = lambda x: x*np.exp(x)-3*x+1
    plot(ax, f, (-2.05, 2.15), CORAL, label=r"$f(x)$")
    plot(ax, lambda x: -2*x+1, (-2.1, 2.2), AMBER, lw=2.0, label=r"$y=-2x+1$")
    pt(ax, 0, 1, r"$(0,1)$", color=INK, offset=(8, 7), fs=8.8)
    legend(ax, "upper left", fs=8.0)
    ax = axs[1]; ax_style(ax, (0.0, 2.5), (0.0, 4.2), r"右：$k=-2$ 时 $F_{-2}(x)=f(-2+x)+f(-2-x)-2f(-2)>0$")
    F = lambda x: np.exp(-2)*((x-2)*np.exp(x)-(x+2)*np.exp(-x)+4)
    plot(ax, F, (0.0, 2.45), TEAL, label=r"$F_{-2}(x)$")
    pt(ax, 0, 0, r"$0$", color=INK, offset=(-10, -14), fs=8.5)
    legend(ax, "upper left", fs=8.0)
    fl.save(fig, OUT / "q31.png", dpi=200)


def q32():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (0.0, 10.5), (0.9, 3.2), r"左：$a_n=1+\frac{2}{n}$，随 $n$ 递减趋于 $1$")
    n = np.arange(1, 11)
    ax.scatter(n, 1+2/n, s=36, color=CORAL, zorder=5, label=r"$a_n=1+\frac{2}{n}$")
    hline(ax, 1, color=AMBER, label=r"$y=1$")
    legend(ax, "upper right", fs=8.2)
    ax = axs[1]; ax_style(ax, (0.2, 5.8), (-42, 92), r"右：$m=1,\dots,5$ 时 $f_m'(-2)$ 的值")
    m = np.arange(1, 6)
    S = (7-(3*m+7)*(-2)**m)/9
    ax.bar(m, S, color=TEAL, width=0.55, alpha=0.9)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    for mi, si in zip(m, S):
        ax.text(mi, si + (3.0 if si >= 0 else -7.0), f"{si:.0f}", ha="center", va="bottom", fontsize=8.0, color=INK)
    ax.set_xticks(m)
    fl.save(fig, OUT / "q32.png", dpi=200)


def q33():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (0.0, np.pi/4+0.06), (3.2, 6.0), r"左：$f(x)=5\cos x-\cos5x$ 在 $[0,\frac{\pi}{4}]$ 上先增后减")
    f = lambda x: 5*np.cos(x)-np.cos(5*x)
    plot(ax, f, (0, np.pi/4+0.06), CORAL, label=r"$f(x)$")
    xsr = np.pi/6
    pt(ax, xsr, 3*np.sqrt(3), r"$(\frac{\pi}{6},3\sqrt{3})$", color=GREEN, offset=(2, 8), fs=8.5)
    vline(ax, np.pi/4, color=FRAME, lw=0.9, ls=":")
    ax.text(np.pi/4+0.03, 5.7, r"$\frac{\pi}{4}$", fontsize=8.5, color=MUTED)
    legend(ax, "lower left", fs=8.0)
    ax = axs[1]; ax_style(ax, (-np.pi, np.pi), (-6.2, 6.4), r"右：全局最大值 $3\sqrt{3}$（$\varphi=0$ 时在 $x=\pm\frac{\pi}{6}$ 取到）")
    plot(ax, f, (-np.pi, np.pi), TEAL, label=r"$5\cos x-\cos5x$")
    hline(ax, 3*np.sqrt(3), color=AMBER, label=r"$y=3\sqrt{3}$")
    pt(ax, np.pi/6, 3*np.sqrt(3), "", color=GREEN, offset=(0, 8))
    pt(ax, -np.pi/6, 3*np.sqrt(3), "", color=GREEN, offset=(0, 8))
    legend(ax, "lower center", fs=8.0)
    fl.save(fig, OUT / "q33.png", dpi=200)


def q34():
    k = 1/6
    f = lambda x: np.log1p(x)-x+0.5*x**2-k*x**3
    x2 = root(f, 1.2, 2.0)
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (-0.5, 2.6), (-1.4, 0.25), r"左：$k=\frac{1}{6}$ 时 $f$ 在 $x_1=1$ 取极大值，零点 $x_2\approx1.388$")
    plot(ax, f, (-0.45, 2.55), CORAL, label=r"$f(x)$")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    pt(ax, 1, f(1), r"$x_1=1$", color=GREEN, offset=(4, 9), fs=8.5)
    pt(ax, x2, 0, r"$x_2$", color=BLUE, offset=(4, -16), fs=8.8)
    legend(ax, "lower left", fs=8.0)
    ax = axs[1]; ax_style(ax, (0.0, 1.0), (-0.35, 0.04), r"右：$g(t)=f(1+t)-f(1-t)$ 在 $(0,1)$ 上单调递减")
    g = lambda t: f(1+t)-f(1-t)
    plot(ax, g, (0.001, 0.99), TEAL, label=r"$g(t)$")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "lower left", fs=8.0)
    fl.save(fig, OUT / "q34.png", dpi=200)


def q38():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-2.0, 2.0), (-4.2, 6.2), r"$a=1$ 时最小值 $0$（$(0,0)$）；$a=1.5$ 时极小值 $<0$")
    plot(ax, lambda x: np.exp(x)-x-1, (-2.0, 1.95), CORAL, label=r"$a=1:\ e^x-x-1$")
    plot(ax, lambda x: np.exp(x)-1.5*x-1.5**3, (-1.8, 1.95), TEAL, lw=2.0, label=r"$a=1.5$")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    pt(ax, 0, 0, r"$(0,0)$", color=CORAL, offset=(8, 8), fs=8.5)
    xm = np.log(1.5)
    ym = np.exp(xm)-1.5*xm-1.5**3
    pt(ax, xm, ym, r"极小值 $<0$", color=TEAL, offset=(-8, -18), fs=8.2)
    legend(ax, "upper left", fs=8.0)
    fl.save(fig, OUT / "q38.png", dpi=200)


# ------------------------------------------------------------------ 2023 extra & 2022
def q21():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (0, 2*np.pi+0.1), (-5.4, 4.6), r"$f(x)=\cos x+(x+1)\sin x+1$ 在 $[0,2\pi]$ 上的最大、最小值")
    f = lambda x: np.cos(x)+(x+1)*np.sin(x)+1
    plot(ax, f, (0, 2*np.pi), CORAL, label=r"$f(x)$")
    pt(ax, np.pi/2, np.pi/2+2, r"$(\frac{\pi}{2},\frac{\pi}{2}+2)$", color=GREEN, offset=(2, 8), fs=8.2)
    pt(ax, 3*np.pi/2, -3*np.pi/2, r"$(\frac{3\pi}{2},-\frac{3\pi}{2})$", color=BLUE, offset=(-10, -18), fs=8.2)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "lower left", fs=8.0)
    fl.save(fig, OUT / "q21.png", dpi=200)


def q22():
    a = 0.45
    fp = lambda x: 2*(a**x*np.log(a)-np.e*x)
    x1 = root(fp, -4.0, -1.0); x2 = root(fp, -0.9, -0.01)
    f = lambda x: 2*a**x - np.e*x**2
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (-4.2, 2.6), (-4.0, 4.0), r"左：$a=0.45\in(\frac{1}{e},1)$，$x_1$ 极小、$x_2$ 极大")
    plot(ax, f, (-4.0, 2.55), CORAL, label=r"$f(x)=2a^x-ex^2$")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    pt(ax, x1, f(x1), r"$x_1$（极小）", color=GREEN, offset=(-18, -20), fs=7.8)
    pt(ax, x2, f(x2), r"$x_2$（极大）", color=BLUE, offset=(4, 8), fs=7.8)
    legend(ax, "lower left", fs=7.8)
    ax = axs[1]; ax_style(ax, (-4.2, 0.3), (-3.2, 3.6), r"右：$f'(x)$ 由负变正再变负，恰有两个零点")
    plot(ax, fp, (-4.15, 0.28), TEAL, label=r"$f'(x)$")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    pt(ax, x1, 0, r"$x_1$", color=GREEN, offset=(-8, 9), fs=8.2)
    pt(ax, x2, 0, r"$x_2$", color=BLUE, offset=(-8, 9), fs=8.2)
    legend(ax, "lower right", fs=7.8)
    fl.save(fig, OUT / "q22.png", dpi=200)


def q41():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (0.0, 1.45), (-2.2, 0.2), r"左：$a=1$ 时 $f(x)=x-\frac{\sin x}{\cos^2x}$ 单调递减")
    f = lambda x: x-np.sin(x)/np.cos(x)**2
    plot(ax, f, (0.01, 1.45), CORAL, label=r"$f(x)$")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "upper right", fs=8.0)
    ax = axs[1]; ax_style(ax, (0.0, 1.4), (-9.0, 1.2), r"右：$f(x)+\sin x=ax-\sin x\tan^2x$：$a\leq0$ 时恒负，$a>0$ 时在 $0$ 附近为正")
    for a, c, lab, ls in [(0.0, TEAL, r"$a=0$（恒负）", "-"), (0.4, BLUE, r"$a=0.4$（近 $0$ 为正，不合）", "--"), (-0.2, CORAL, r"$a=-0.2$", "-")]:
        plot(ax, lambda x, a=a: a*x-np.sin(x)*np.tan(x)**2, (0.01, 1.4), c, lw=1.9, ls=ls, label=lab)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "lower left", fs=7.6)
    fl.save(fig, OUT / "q41.png", dpi=200)


def q42():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (0.0, 1.5), (-4.5, 6.0), r"左：$a=8$ 时 $f(x)=8x-\frac{\sin x}{\cos^3x}$ 在 $\frac{\pi}{4}$ 处由增变减")
    f = lambda x: 8*x-np.sin(x)/np.cos(x)**3
    plot(ax, f, (0.01, 1.48), CORAL, label=r"$f(x)$")
    pt(ax, np.pi/4, f(np.pi/4), r"极大 $(\frac{\pi}{4},2\pi-2)$", color=GREEN, offset=(-10, 8), fs=7.8)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "lower left", fs=7.8)
    ax = axs[1]; ax_style(ax, (0.0, 1.2), (-0.2, 4.8), r"右：$K(x)=\sin^2x+\frac{1}{2}\tan^2x-\frac{3}{2}x^2>0\ (x>0)$")
    K = lambda x: np.sin(x)**2+0.5*np.tan(x)**2-1.5*x**2
    plot(ax, K, (0.001, 1.15), TEAL, label=r"$K(x)$")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "upper left", fs=7.8)
    fl.save(fig, OUT / "q42.png", dpi=200)


def q43():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-1.6, 1.1), (-0.2, 4.8), r"$a=1$ 时 $f(x)=e^x+1-x$ 在 $x=0$ 取最小值 $2>\frac{3}{2}$")
    plot(ax, lambda x: np.exp(x)+1-x, (-1.55, 1.05), CORAL, label=r"$f(x)=e^x+1-x$")
    hline(ax, 1.5, color=AMBER, label=r"$2\ln a+\frac{3}{2}=\frac{3}{2}$（$a=1$）")
    pt(ax, 0, 2, r"$(0,2)$", color=GREEN, offset=(8, 6), fs=8.5)
    legend(ax, "upper left", fs=8.0)
    fl.save(fig, OUT / "q43.png", dpi=200)


def q44():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (0.0, 1.01), (0.0, 1.02), r"左：$x-x^2<\sin x<x$（$0<x<1$）")
    x = np.linspace(0.001, 1.0, 400)
    ax.plot(x, np.sin(x), color=CORAL, lw=2.3, label=r"$\sin x$")
    ax.plot(x, x, color=TEAL, lw=2.0, label=r"$x$")
    ax.plot(x, x-x**2, color=BLUE, lw=2.0, ls="--", label=r"$x-x^2$")
    legend(ax, "lower right", fs=8.0)
    ax = axs[1]; ax_style(ax, (-0.85, 0.85), (0.55, 1.55), r"右：$a=1$（$\leq\sqrt{2}$）时 $0$ 为极小；$a=2$（$>\sqrt{2}$）时为极大")
    for a, c, lab in [(1.0, BLUE, r"$a=1$"), (2.0, CORAL, r"$a=2$")]:
        f = lambda x, a=a: np.cos(a*x)-np.log(1-x**2)
        plot(ax, f, (-0.8, 0.8), c, label=lab)
    pt(ax, 0, 1, r"$(0,1)$", color=INK, offset=(-10, -15), fs=8.4)
    legend(ax, "lower center", fs=8.0)
    fl.save(fig, OUT / "q44.png", dpi=200)


def q45():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (0.25, 4.0), (-5.5, 0.8), r"左：$a=0$ 时 $f(x)=-\frac{1}{x}-\ln x$ 在 $x=1$ 取最大值 $-1$")
    plot(ax, lambda x: -1/x-np.log(x), (0.25, 3.9), CORAL, label=r"$f(x)$")
    hline(ax, -1, color=AMBER, label=r"$y=-1$")
    pt(ax, 1, -1, r"$(1,-1)$", color=GREEN, offset=(8, 6), fs=8.4)
    legend(ax, "lower left", fs=7.8)
    ax = axs[1]; ax_style(ax, (0.07, 3.6), (-7, 6), r"右：$a=\frac{1}{2}$ 与 $a=2$ 时都恰有一个零点")
    for a, c, lab in [(0.5, TEAL, r"$a=\frac{1}{2}$"), (2.0, BLUE, r"$a=2$")]:
        f = lambda x, a=a: a*x-1/x-(a+1)*np.log(x)
        plot(ax, f, (0.08, 3.5), c, label=lab)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "upper left", fs=7.8)
    fl.save(fig, OUT / "q45.png", dpi=200)


def q46():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (-0.9, 2.5), (-3, 3), r"左：$a=-2$ 时在 $(-1,0)$ 与 $(0,+\infty)$ 各有一个零点")
    f = lambda x: np.log1p(x)-2*x*np.exp(-x)
    plot(ax, f, (-0.92, -0.001), TEAL, label=r"$a=-2$")
    plot(ax, f, (0.001, 2.45), TEAL)
    for r in [root(f, -0.9999, -0.9), root(f, 0.5, 1.5)]:
        ax.scatter([r], [0], s=34, color=AMBER, zorder=8)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "lower left", fs=7.8)
    ax = axs[1]; ax_style(ax, (-0.9, 2.5), (-3, 3), r"右：$a=-\frac{1}{2}\geq-1$ 时 $(0,+\infty)$ 上恒正，无零点")
    g = lambda x: np.log1p(x)-0.5*x*np.exp(-x)
    plot(ax, g, (-0.92, -0.001), CORAL, label=r"$a=-\frac{1}{2}$")
    plot(ax, g, (0.001, 2.45), CORAL)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "lower left", fs=7.8)
    fl.save(fig, OUT / "q46.png", dpi=200)


def q47():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-2.2, 2.2), (-3.2, 7.2), r"第(1)问：$f$ 在 $(-1,0)$ 的切线 $y=2x+2$ 也是 $g(x)=x^2+3$ 的切线")
    plot(ax, lambda x: x**3-x, (-2.05, 2.0), CORAL, label=r"$f(x)=x^3-x$")
    plot(ax, lambda x: x**2+3, (-1.85, 1.95), TEAL, label=r"$g(x)=x^2+3$")
    plot(ax, lambda x: 2*x+2, (-2.2, 1.4), AMBER, lw=2.0, label=r"$y=2x+2$")
    pt(ax, -1, 0, r"$(-1,0)$", color=CORAL, offset=(-12, -16), fs=8.2)
    pt(ax, 1, 4, r"$(1,4)$", color=TEAL, offset=(6, 6), fs=8.2)
    legend(ax, "upper left", fs=7.8)
    fl.save(fig, OUT / "q47.png", dpi=200)


def q48():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (0.25, 3.0), (-3, 5), r"左：$a=e+1$ 时 $f(x)\geq0$，最小值 $f(1)=0$")
    f0 = lambda x: np.exp(x)/x-np.log(x)+x-(np.e+1)
    plot(ax, f0, (0.27, 2.95), CORAL, label=r"$a=e+1$")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    pt(ax, 1, 0, r"$(1,0)$", color=GREEN, offset=(4, 9), fs=8.2)
    legend(ax, "upper left", fs=7.8)
    ax = axs[1]; ax_style(ax, (0.25, 2.6), (-3, 3.2), r"右：$a=4>e+1$ 时有两个零点 $x_1<x_2$，且 $x_1x_2<1$")
    f4 = lambda x: np.exp(x)/x-np.log(x)+x-4
    plot(ax, f4, (0.27, 2.55), TEAL, label=r"$a=4$")
    x1, x2 = root(f4, 0.3, 0.99), root(f4, 1.01, 2.0)
    pt(ax, x1, 0, r"$x_1$", color=BLUE, offset=(0, 8), fs=8.4)
    pt(ax, x2, 0, r"$x_2$", color=BLUE, offset=(-4, 8), fs=8.4)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "lower left", fs=7.8)
    fl.save(fig, OUT / "q48.png", dpi=200)


def q49():
    # common tangent construction
    F = lambda t: 2*np.exp(t)-t-np.exp(np.exp(t))
    t0 = root(F, -4.0, -0.05)
    u = t0; v = np.exp(u); w = np.exp(v); b = np.exp(u)-u
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (-1.6, 2.6), (-0.3, 4.8), r"左：$f(x)=e^x-x$ 与 $g(x)=x-\ln x$ 的最小值都为 $1$")
    xf = np.linspace(-1.55, 2.3, 500)
    xg = np.linspace(0.22, 2.55, 500)
    ax.plot(xf, np.exp(xf)-xf, color=CORAL, lw=2.3, label=r"$f(x)=e^x-x$")
    ax.plot(xg, xg-np.log(xg), color=TEAL, lw=2.3, label=r"$g(x)=x-\ln x$")
    hline(ax, 1, color=AMBER, label=r"$y=1$")
    pt(ax, 0, 1, r"$(0,1)$", color=CORAL, offset=(-16, 8), fs=8.0)
    pt(ax, 1, 1, r"$(1,1)$", color=TEAL, offset=(6, 8), fs=8.0)
    legend(ax, "upper left", fs=7.8)
    ax = axs[1]; ax_style(ax, (-1.4, 2.7), (-0.3, 4.4), r"右：取 $b=f(u)$，三交点横坐标 $u<v<w$ 成等差数列")
    ax.plot(xf, np.exp(xf)-xf, color=CORAL, lw=2.2, label=r"$f(x)$")
    ax.plot(xg, xg-np.log(xg), color=TEAL, lw=2.2, label=r"$g(x)$")
    hline(ax, b, color=AMBER, label=r"$y=b$")
    for xv, lab, off in [(u, r"$u$", (-4, 8)), (v, r"$v$", (0, 9)), (w, r"$w$", (4, 8))]:
        pt(ax, xv, b, lab, color=INK, offset=off, fs=9.0)
    legend(ax, "upper left", fs=7.6)
    fl.save(fig, OUT / "q49.png", dpi=200)


def q50():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (-2.6, 1.3), (-2.4, 4.2), r"左：$a=1$ 时 $f(x)=(x-1)e^x$：在 $(-\infty,0)$ 递减，在 $(0,+\infty)$ 递增")
    f = lambda x: (x-1)*np.exp(x)
    plot(ax, f, (-2.5, 1.25), CORAL, label=r"$f(x)=(x-1)e^x$")
    hline(ax, -1, color=AMBER, label=r"$y=-1$")
    pt(ax, 0, -1, r"$(0,-1)$", color=GREEN, offset=(8, 6), fs=8.4)
    legend(ax, "lower right", fs=7.8)
    ax = axs[1]; ax_style(ax, (0.0, 2.0), (-3.0, 0.5), r"右：$h_a(x)=xe^{ax}-e^x+1$：$a=\frac{1}{2}$ 时 $x>0$ 恒负")
    for a, c, lab, ls in [(0.5, TEAL, r"$a=\frac{1}{2}$", "-"), (0.75, BLUE, r"$a=0.75$（近 $0$ 为正）", "--"), (0.2, CORAL, r"$a=0.2$", ":")]:
        plot(ax, lambda x, a=a: x*np.exp(a*x)-np.exp(x)+1, (0.001, 1.95), c, lw=2.0, ls=ls, label=lab)
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    legend(ax, "lower left", fs=7.6)
    fl.save(fig, OUT / "q50.png", dpi=200)


# ------------------------------------------------------------------ appendix
def a1():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-1.3, 3.3), (-6.5, 10.0), r"$a=3>\frac{e^2}{4}$ 时极小值 $<0$；$a=\frac{e^2}{4}$ 时极小值恰为 $0$")
    plot(ax, lambda x: np.exp(x)-3*x**2, (-1.25, 3.1), CORAL, label=r"$a=3$")
    plot(ax, lambda x: np.exp(x)-(np.e**2/4)*x**2, (-1.3, 3.3), TEAL, lw=2.0, ls="--", label=r"$a=\frac{e^2}{4}$")
    hline(ax, 0, color=FRAME, lw=0.8, ls="-")
    pt(ax, 2, 0, r"$(2,0)$", color=GREEN, offset=(6, 8), fs=8.4)
    xm = root(lambda x: np.exp(x)-6*x, 1.5, 3.0)
    pt(ax, xm, np.exp(xm)-3*xm**2, r"极小值 $<0$", color=CORAL, offset=(-18, -20), fs=8.2)
    legend(ax, "upper left", fs=7.8)
    fl.save(fig, OUT / "a1.png", dpi=200)


def a2():
    fig, ax = fl.new_fig(1, 1, width=9.2, height=4.4)
    ax_style(ax, (-0.6, 4.2), (-0.25, 0.5), r"$f(x)=xe^{-x}$ 与 $y=b$：两交点 $x_1<1<x_2$，且 $x_1+x_2>2$")
    plot(ax, lambda x: x*np.exp(-x), (-0.55, 4.1), CORAL, label=r"$f(x)=xe^{-x}$")
    b = 0.3
    roots = [root(lambda x: x*np.exp(-x)-b, 0.01, 0.99), root(lambda x: x*np.exp(-x)-b, 1.01, 4.0)]
    hline(ax, b, color=AMBER, label=r"$y=b$")
    vline(ax, 1, color=TEAL, lw=1.3, ls="--")
    pt(ax, roots[0], b, r"$x_1$", color=INK, offset=(-8, 9), fs=8.6)
    pt(ax, roots[1], b, r"$x_2$", color=INK, offset=(4, 9), fs=8.6)
    ax.text(1.05, 0.43, r"极值点 $x=1$", color=TEAL, fontsize=8.4)
    legend(ax, "upper left", fs=7.8)
    fl.save(fig, OUT / "a2.png", dpi=200)


def a3():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (-0.8, 0.8), (0.2, 4.2), r"左：$F(x)=e^xf(x)$（模型 $f=e^{2x}$）：$F$ 递增，$F(x)>1\Leftrightarrow x>0$")
    x = np.linspace(-0.75, 0.65, 300)
    ax.plot(x, np.exp(3*x), color=CORAL, lw=2.3, label=r"$F(x)=e^xf(x)$")
    hline(ax, 1, color=AMBER, label=r"$y=1=F(0)$")
    ax.axvspan(0, 0.65, color=LIGHT_AMBER, alpha=0.65, zorder=0)
    pt(ax, 0, 1, r"$(0,1)$", color=INK, offset=(4, 9), fs=8.2)
    legend(ax, "upper left", fs=7.8)
    ax = axs[1]; ax_style(ax, (-0.8, 0.8), (0.2, 4.2), r"右：$G(x)=e^{-x}f(x)$（模型 $f=e^{2x}$）：$G$ 递增，$x>0$ 时 $G>1$")
    ax.plot(x, np.exp(x), color=TEAL, lw=2.3, label=r"$G(x)=e^{-x}f(x)$")
    hline(ax, 1, color=AMBER, label=r"$y=1=G(0)$")
    ax.axvspan(0, 0.65, color=LIGHT_TEAL, alpha=0.65, zorder=0)
    pt(ax, 0, 1, r"$(0,1)$", color=INK, offset=(4, 9), fs=8.2)
    legend(ax, "upper left", fs=7.8)
    fl.save(fig, OUT / "a3.png", dpi=200)


def a4():
    fig, axs = fl.new_fig(2, 1, width=10.2, height=4.2, wspace=0.24)
    ax = axs[0]; ax_style(ax, (-1.3, 3.3), (-6.5, 6.5), r"左：$f(x)=x^3-3x^2+1$ 关于中心 $(1,-1)$ 对称")
    f = lambda x: x**3-3*x**2+1
    plot(ax, f, (-1.25, 3.25), CORAL, label=r"$f(x)$")
    pt(ax, 1, -1, r"中心 $(1,-1)$", color=PURPLE, offset=(8, -6), fs=8.2)
    ax.scatter([1], [-1], marker="+", s=80, color=PURPLE, zorder=8)
    hline(ax, 1, color=GREEN, label=r"$m=1$")
    hline(ax, -3, color=BLUE, label=r"$m=-3$")
    legend(ax, "lower right", fs=7.6)
    ax = axs[1]; ax_style(ax, (-2.3, 2.3), (-4.5, 4.5), r"右：平移后 $h(t)=t^3-3t$，极值 $\pm2$；水平线 $y=m+1$")
    h = lambda t: t**3-3*t
    plot(ax, h, (-2.25, 2.25), TEAL, label=r"$h(t)=t^3-3t$")
    hline(ax, 2, color=GREEN, label=r"$m+1=2$")
    hline(ax, -2, color=BLUE, label=r"$m+1=-2$")
    pt(ax, -1, 2, r"极大 $2$", color=GREEN, offset=(-8, 8), fs=7.8)
    pt(ax, 1, -2, r"极小 $-2$", color=BLUE, offset=(4, -16), fs=7.8)
    legend(ax, "lower right", fs=7.6)
    fl.save(fig, OUT / "a4.png", dpi=200)


FIGS = {name: fn for name, fn in list(globals().items()) if callable(fn) and (name.startswith("q") and len(name) == 3 or name in ("a1", "a2", "a3", "a4"))}

if __name__ == "__main__":
    import sys
    todo = sys.argv[1:] if len(sys.argv) > 1 else sorted(FIGS)
    for k in todo:
        FIGS[k]()
        print("done", k)
