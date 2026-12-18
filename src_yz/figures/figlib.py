# -*- coding: utf-8 -*-
"""Shared matplotlib helpers for precise conic-section figures."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Polygon, Circle, FancyArrowPatch
from matplotlib.lines import Line2D
import matplotlib.font_manager as fm

# Fonts: use Microsoft YaHei for Chinese, STIX for math.
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "stix"
plt.rcParams["font.size"] = 10
plt.rcParams["axes.linewidth"] = 0.8

INK = "#1F2937"
MUTED = "#6B7280"
GRID = "#E5E7EB"
FRAME = "#9CA3AF"
ELL = "#C8553D"      # ellipse
HYP = "#0F766E"      # hyperbola
PAR = "#3B5BDB"      # parabola
LINE = "#374151"
ACC = "#D97706"      # accent / key lines
PURPLE = "#7C3AED"
CYAN = "#0891B2"
PINK = "#DB2777"
GREEN = "#15803D"
FILL_BLUE = "#DBEAFE"
FILL_AMBER = "#FEF3C7"
FILL_ROSE = "#FFE4E6"
FILL_TEAL = "#CCFBF1"


def new_fig(ncols=1, nrows=1, width=10.0, height=4.9, wspace=0.16, hspace=0.25, width_ratios=None):
    fig, axes = plt.subplots(nrows, ncols, figsize=(width, height),
                             gridspec_kw={"wspace": wspace, "hspace": hspace, "width_ratios": width_ratios})
    fig.patch.set_facecolor("white")
    return fig, axes


def setup_ax(ax, xlim, ylim, title=None, equal=True, grid=True, ticks=True, axis_labels=True):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    if equal:
        ax.set_aspect("equal", adjustable="box")
    if grid:
        ax.grid(True, color=GRID, linewidth=0.65, linestyle="-", alpha=0.9, zorder=0)
    ax.set_axisbelow(True)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    for sp in ["left", "bottom"]:
        ax.spines[sp].set_color(FRAME)
        ax.spines[sp].set_linewidth(0.8)
    ax.tick_params(colors=MUTED, labelsize=8.5, length=3, width=0.7)
    if not ticks:
        ax.set_xticks([]); ax.set_yticks([])
    # axes through origin
    if xlim[0] < 0 < xlim[1]:
        ax.axvline(0, color=FRAME, linewidth=0.9, zorder=1)
    if ylim[0] < 0 < ylim[1]:
        ax.axhline(0, color=FRAME, linewidth=0.9, zorder=1)
    if axis_labels:
        xr = xlim[1] - xlim[0]; yr = ylim[1] - ylim[0]
        ax.annotate("$x$", xy=(xlim[1], 0), xytext=(-4, -12), textcoords="offset points",
                    ha="right", va="top", color=MUTED, fontsize=10)
        ax.annotate("$y$", xy=(0, ylim[1]), xytext=(6, -2), textcoords="offset points",
                    ha="left", va="top", color=MUTED, fontsize=10)
        if xlim[0] < 0 < xlim[1] and ylim[0] < 0 < ylim[1]:
            ax.annotate("$O$", xy=(0, 0), xytext=(-8, -11), textcoords="offset points",
                        ha="right", va="top", color=INK, fontsize=9.5)
    if title:
        ax.set_title(title, fontsize=10.5, color=INK, pad=7, loc="left", fontweight="bold")
    return ax


def plot_ellipse(ax, a, b, cx=0.0, cy=0.0, color=ELL, lw=2.3, alpha=1.0, theta=None, label=None, zorder=4, ls="-"):
    t = np.linspace(0, 2 * np.pi, 900) if theta is None else np.linspace(theta[0], theta[1], 600)
    ax.plot(cx + a * np.cos(t), cy + b * np.sin(t), color=color, lw=lw, alpha=alpha, ls=ls,
            zorder=zorder, solid_capstyle="round", label=label)


def plot_hyperbola(ax, a, b, cx=0.0, cy=0.0, color=HYP, lw=2.3, xr=None, yr=None, orient="horizontal",
                   left=True, right=True, alpha=1.0, ls="-", zorder=4, label=None):
    """Plot hyperbola. orient horizontal: (x-cx)^2/a^2-(y-cy)^2/b^2=1.
    xr=(xmin,xmax) in absolute coords for clipping; yr=(ymin,ymax)."""
    if orient == "horizontal":
        if yr is None:
            yr = (cy - 4 * b, cy + 4 * b)
        y = np.linspace(max(yr[0], cy - 30 * b), min(yr[1], cy + 30 * b), 1400)
        u = 1 + ((y - cy) / b) ** 2
        x = np.sqrt(u) * a
        for sign, flag in [(1, right), (-1, left)]:
            if not flag: continue
            xx = cx + sign * x
            mask = np.ones_like(xx, dtype=bool)
            if xr is not None:
                mask &= (xx >= xr[0]) & (xx <= xr[1])
            mask &= (y >= yr[0]) & (y <= yr[1])
            ax.plot(xx[mask], y[mask], color=color, lw=lw, alpha=alpha, ls=ls, zorder=zorder,
                    solid_capstyle="round", label=label if sign == 1 else None)
    else:  # vertical: (y-cy)^2/a^2-(x-cx)^2/b^2=1
        if xr is None:
            xr = (cx - 4 * b, cx + 4 * b)
        x = np.linspace(max(xr[0], cx - 30 * b), min(xr[1], cx + 30 * b), 1400)
        u = 1 + ((x - cx) / b) ** 2
        y = np.sqrt(u) * a
        for sign, flag in [(1, right), (-1, left)]:
            if not flag: continue
            yy = cy + sign * y
            mask = np.ones_like(yy, dtype=bool)
            if yr is not None:
                mask &= (yy >= yr[0]) & (yy <= yr[1])
            mask &= (x >= xr[0]) & (x <= xr[1])
            ax.plot(x[mask], yy[mask], color=color, lw=lw, alpha=alpha, ls=ls, zorder=zorder,
                    solid_capstyle="round", label=label if sign == 1 else None)


def plot_parabola(ax, p, orient="right", vertex=(0.0, 0.0), trange=None, color=PAR, lw=2.3,
                  alpha=1.0, ls="-", zorder=4, label=None):
    """orient right: y^2=2p x; left: y^2=-2p x; up: x^2=2p y; down: x^2=-2p y."""
    vx, vy = vertex
    if trange is None:
        if orient in ("right", "left"):
            trange = (-5, 5)
        else:
            trange = (-5, 5)
    t = np.linspace(trange[0], trange[1], 1200)
    if orient == "right":
        x = vx + p * t ** 2 / 2; y = vy + p * t
    elif orient == "left":
        x = vx - p * t ** 2 / 2; y = vy + p * t
    elif orient == "up":
        x = vx + p * t; y = vy + p * t ** 2 / 2
    else:
        x = vx + p * t; y = vy - p * t ** 2 / 2
    ax.plot(x, y, color=color, lw=lw, alpha=alpha, ls=ls, zorder=zorder, solid_capstyle="round", label=label)


def plot_line(ax, P, Q, color=LINE, lw=1.5, ls="-", alpha=1.0, zorder=3, label=None, extend=0.18,
              xlim=None, ylim=None):
    """Draw the line through P,Q clipped to current axes, extended a little."""
    P = np.asarray(P, float); Q = np.asarray(Q, float)
    d = Q - P
    if np.linalg.norm(d) < 1e-12:
        return
    xl = xlim if xlim is not None else ax.get_xlim()
    yl = ylim if ylim is not None else ax.get_ylim()
    # Liang-Barsky style clipping with extension
    ts = []
    for (p0, dd, lo, hi) in [(P[0], d[0], xl[0], xl[1]), (P[1], d[1], yl[0], yl[1])]:
        if abs(dd) < 1e-14:
            if p0 < lo or p0 > hi:
                ts = None; break
        else:
            ts.extend([(lo - p0) / dd, (hi - p0) / dd])
    if ts is None:
        t0, t1 = 0.0, 1.0
    else:
        # find all t where line inside both ranges
        tmin, tmax = -np.inf, np.inf
        for (p0, dd, lo, hi) in [(P[0], d[0], xl[0], xl[1]), (P[1], d[1], yl[0], yl[1])]:
            if abs(dd) >= 1e-14:
                a = (lo - p0) / dd; b = (hi - p0) / dd
                if a > b: a, b = b, a
                tmin = max(tmin, a); tmax = min(tmax, b)
        t0, t1 = tmin, tmax
        if t0 > t1:
            return
    A = P + (t0 - extend * (t1 - t0)) * d if True else P + t0 * d
    B = P + (t1 + extend * (t1 - t0)) * d
    # recalc endpoints to clips for clipping after extending
    def clip(Pt, dt):
        tm, tx = 0.0, 1.0
        for (p0, dd, lo, hi) in [(Pt[0], dt[0], xl[0], xl[1]), (Pt[1], dt[1], yl[0], yl[1])]:
            if abs(dd) < 1e-14:
                if p0 < lo or p0 > hi: return None
            else:
                a = (lo - p0) / dd; b = (hi - p0) / dd
                if a > b: a, b = b, a
                tm = max(tm, a); tx = min(tx, b)
        if tm > tx: return None
        return np.array([Pt[0] + tm * dt[0], Pt[1] + tm * dt[1]]), np.array([Pt[0] + tx * dt[0], Pt[1] + tx * dt[1]])
    # Extended line clipped
    E0 = P + (t0 - extend * max(t1 - t0, 1e-9)) * d
    E1 = P + (t1 + extend * max(t1 - t0, 1e-9)) * d
    res = clip(E0, E1 - E0)
    if res is None:
        return
    A2, B2 = res
    ax.plot([A2[0], B2[0]], [A2[1], B2[1]], color=color, lw=lw, ls=ls, alpha=alpha, zorder=zorder,
            solid_capstyle="round", label=label)


def dashed_seg(ax, P, Q, color=ACC, lw=1.4, ls=(0, (4, 3)), alpha=1.0, zorder=3, label=None):
    ax.plot([P[0], Q[0]], [P[1], Q[1]], color=color, lw=lw, ls=ls, alpha=alpha, zorder=zorder, label=label)


def point(ax, x, y, label=None, color=INK, offset=(6, 6), size=28, zorder=8, ha="left", va="bottom",
          fs=10, marker="o", edge="white"):
    ax.scatter([x], [y], s=size, color=color, zorder=zorder, edgecolors=edge, linewidths=0.9, marker=marker)
    if label:
        ax.annotate(label, xy=(x, y), xytext=offset, textcoords="offset points", ha=ha, va=va,
                    color=color, fontsize=fs, zorder=zorder + 1,
                    bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.78))


def shade_poly(ax, pts, color=FILL_BLUE, alpha=0.65, zorder=1, edge=None, lw=0.8, ls="-"):
    poly = Polygon(np.asarray(pts, float), closed=True, facecolor=color, edgecolor=edge if edge else "none",
                   alpha=alpha, zorder=zorder, linewidth=lw, linestyle=ls)
    ax.add_patch(poly)


def shade_region_between(ax, x, y1, y2, color=FILL_BLUE, alpha=0.65, zorder=1):
    ax.fill_between(x, y1, y2, color=color, alpha=alpha, zorder=zorder, linewidth=0)


def right_angle(ax, vertex, p1, p2, size=0.28, color=INK, lw=1.1, zorder=7, fill=False):
    v = np.asarray(vertex, float)
    u1 = np.asarray(p1, float) - v; u1 = u1 / np.linalg.norm(u1)
    u2 = np.asarray(p2, float) - v; u2 = u2 / np.linalg.norm(u2)
    a = v + size * u1; b = a + size * u2; c = v + size * u2
    ax.plot([a[0], b[0], c[0]], [a[1], b[1], c[1]], color=color, lw=lw, zorder=zorder)
    if fill:
        ax.add_patch(Polygon([v, a, b, c], closed=True, facecolor=color, alpha=0.1, edgecolor="none", zorder=zorder - 1))


def angle_arc(ax, vertex, p1, p2, radius=0.5, color=INK, lw=1.1, label=None, label_fs=9, label_offset=0.0,
              label_color=None, zorder=7, minor=True, ls="-"):
    v = np.asarray(vertex, float)
    a1 = np.arctan2(p1[1] - v[1], p1[0] - v[0])
    a2 = np.arctan2(p2[1] - v[1], p2[0] - v[0])
    d = (a2 - a1 + np.pi) % (2 * np.pi) - np.pi  # signed in (-pi, pi]
    if not minor:
        d = d - 2 * np.pi if d > 0 else d + 2 * np.pi
    # arc from a1 to a1+d
    n = 80
    t = np.linspace(0, d, n)
    xs = v[0] + radius * np.cos(a1 + t); ys = v[1] + radius * np.sin(a1 + t)
    ax.plot(xs, ys, color=color, lw=lw, zorder=zorder, ls=ls)
    if label:
        mid = a1 + d / 2
        rr = radius + label_offset
        ax.annotate(label, xy=(v[0] + rr * np.cos(mid), v[1] + rr * np.sin(mid)),
                    ha="center", va="center", color=label_color or color, fontsize=label_fs, zorder=zorder + 1,
                    bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="none", alpha=0.8))


def arrow(ax, P, Q, color=ACC, lw=1.5, ms=10, zorder=6, ls="-", shrinkA=0, shrinkB=0):
    ar = FancyArrowPatch(P, Q, arrowstyle="-|>", mutation_scale=ms, color=color, lw=lw,
                         linestyle=ls, zorder=zorder, shrinkA=shrinkA, shrinkB=shrinkB)
    ax.add_patch(ar)


def vec_arrow(ax, P, Q, color=ACC, lw=1.6, ms=11, zorder=6, label=None, label_offset=(4, 4)):
    arrow(ax, P, Q, color=color, lw=lw, ms=ms, zorder=zorder)
    if label:
        mid = ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
        ax.annotate(label, xy=mid, xytext=label_offset, textcoords="offset points", color=color, fontsize=9.5,
                    zorder=zorder + 1, bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.75))


def asymptotes(ax, a, b, cx=0.0, cy=0.0, orient="horizontal", color=MUTED, lw=1.1, ls=(0, (6, 4)), alpha=0.85,
               zorder=2, labels=None):
    xl = ax.get_xlim(); yl = ax.get_ylim()
    if orient == "horizontal":
        for s in (1, -1):
            xs = np.array([xl[0] - 1, xl[1] + 1])
            ys = cy + s * b / a * (xs - cx)
            ax.plot(xs, ys, color=color, lw=lw, ls=ls, alpha=alpha, zorder=zorder)
            if labels:
                ax.annotate(labels.get(s, ""), xy=(xs[1] - 0.25 * (xs[1] - xs[0]), ys[1]), xytext=(-4, 4),
                            textcoords="offset points", color=color, fontsize=8.5, ha="right", va="bottom")
    else:
        for s in (1, -1):
            ys = np.array([yl[0] - 1, yl[1] + 1])
            xs = cx + s * a / b * (ys - cy)
            ax.plot(xs, ys, color=color, lw=lw, ls=ls, alpha=alpha, zorder=zorder)


def legend_line(ax, color, label, loc="upper right", extra=None, fs=8.5, ncol=1, frame=True, **kw):
    handles = [Line2D([0], [0], color=color, lw=2.0, label=label)]
    if extra:
        handles += extra
    leg = ax.legend(handles=handles, loc=loc, fontsize=fs, ncol=ncol, frameon=frame,
                    facecolor="white", edgecolor="none", framealpha=0.9, handlelength=1.8, borderpad=0.35, **kw)
    return leg


def save(fig, path, dpi=200, pad=0.12):
    fig.savefig(path, dpi=dpi, bbox_inches="tight", pad_inches=pad, facecolor="white")
    plt.close(fig)
