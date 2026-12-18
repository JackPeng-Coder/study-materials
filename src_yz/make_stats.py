# -*- coding: utf-8 -*-
"""Generate the statistics overview chart for the selected-hard-questions book."""
from pathlib import Path
from collections import Counter
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets_yz" / "stats_overview.png"

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "stix"
INK = "#1F2937"; MUTED = "#4B5563"; GRID = "#E5E7EB"
TEAL = "#1E3A5F"; CORAL = "#B04A3A"; BLUE = "#4C6F91"; PUR = "#D08B7F"; AMB = "#7C97B0"; GREEN = "#E0A99E"


def make_stats_chart(stats, questions, examples):
    fig = plt.figure(figsize=(11.2, 8.6), dpi=220)
    fig.patch.set_facecolor("white")
    gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.22], width_ratios=[1.42, 0.58], hspace=0.52, wspace=0.22)
    # (a) stacked bars by year
    ax = fig.add_subplot(gs[0, 0])
    years = sorted(stats["years"].keys(), reverse=True)
    cats = ["概率统计", "立体几何", "数列", "三角", "函数", "解析几何", "新定义"]
    colors = {"概率统计": "#1E3A5F", "立体几何": "#B04A3A", "数列": "#4C6F91", "三角": "#D08B7F", "函数": "#7C97B0", "解析几何": "#E0A99E", "新定义": "#A9BCCB"}
    bottom = np.zeros(len(years))
    for cat in cats:
        vals = np.array([sum(1 for q in questions if q.year == y and q.curve == cat) for y in years])
        if vals.sum() == 0:
            continue
        ax.bar([str(y) for y in years], vals, bottom=bottom, color=colors[cat], width=0.62,
               label=cat, edgecolor="white", linewidth=1.0)
        for i, v in enumerate(vals):
            if v > 0:
                ax.text(i, bottom[i] + v / 2, str(v), ha="center", va="center", color="white", fontsize=12.2, fontweight="bold")
        bottom += vals
    for i, y in enumerate(years):
        ax.text(i, bottom[i] + 0.25, str(int(bottom[i])), ha="center", va="bottom", color=INK, fontsize=14.0, fontweight="bold")
    ax.set_ylim(0, max(bottom) + 3.4)
    ax.set_title("(a) 分年份 × 板块（去重题数）", fontsize=15.5, color=INK, loc="left", fontweight="bold", pad=8)
    ax.tick_params(colors=MUTED, labelsize=12.2)
    ax.grid(axis="y", color=GRID, linewidth=0.7); ax.set_axisbelow(True)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    for sp in ["left", "bottom"]:
        ax.spines[sp].set_color("#9CA3AF")
    ax.legend(ncol=4, fontsize=10.4, frameon=False, loc="upper left", bbox_to_anchor=(0.0, 1.03),
              columnspacing=0.8, handlelength=1.1, handletextpad=0.35)
    # (b) question types
    ax = fig.add_subplot(gs[0, 1])
    order = ["单选", "多选", "填空", "解答"]
    cnt = Counter(q.qtype for q in questions)
    vals = [cnt.get(k, 0) for k in order]
    ypos = np.arange(len(order))[::-1]
    ax.barh(ypos, vals, color=["#1E3A5F", "#B04A3A", "#4C6F91", "#D08B7F"], height=0.54)
    for yp, v in zip(ypos, vals):
        ax.text(v + 0.35, yp, f"{v}", va="center", color=INK, fontsize=14.0, fontweight="bold")
    ax.set_yticks(ypos); ax.set_yticklabels(order, fontsize=13.0, color=INK)
    ax.set_xlim(0, max(vals) + 4)
    ax.set_title("(b) 题型分布（题）", fontsize=15.5, color=INK, loc="left", fontweight="bold", pad=8)
    ax.set_xticks([])
    for sp in ["top", "right", "bottom"]:
        ax.spines[sp].set_visible(False)
    ax.spines["left"].set_color("#9CA3AF")
    # (c) top methods
    ax = fig.add_subplot(gs[1, :])
    from content.model import METHOD_NAMES
    usage = stats["method_usage"]
    items = sorted([(c, len(v)) for c, v in usage.items() if len(v) > 0], key=lambda x: (-x[1], x[0]))[:12][::-1]
    labels = [f"{c}　{METHOD_NAMES[c]}" for c, _ in items]
    vals = [v for _, v in items]
    ypos = np.arange(len(items))
    ax.barh(ypos, vals, color="#1E3A5F", height=0.62, alpha=0.96)
    for yp, v in zip(ypos, vals):
        ax.text(v + 0.25, yp, str(v), va="center", color=INK, fontsize=12.5)
    ax.set_yticks(ypos); ax.set_yticklabels(labels, fontsize=12.0, color=INK)
    ax.set_xlim(0, max(vals) + 2.6)
    ax.set_title("(c) 正题方法使用频次 Top 12（按题目计；同题可对应多种方法）", fontsize=15.5, color=INK, loc="left", fontweight="bold", pad=8)
    ax.tick_params(axis="x", colors=MUTED, labelsize=11.5)
    ax.grid(axis="x", color=GRID, linewidth=0.7); ax.set_axisbelow(True)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    for sp in ["left", "bottom"]:
        ax.spines[sp].set_color("#9CA3AF")
    fig.subplots_adjust(left=0.285, right=0.985, top=0.95, bottom=0.065)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=220, facecolor="white")
    plt.close(fig)
    return OUT
