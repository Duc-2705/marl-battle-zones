#!/usr/bin/env python3
"""Generate 5 English publication-grade vector PDF figures (IEEE house style) for the MARL Battle-Zones report."""

from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.colors import LinearSegmentedColormap
import numpy as np

OUT_DIR = Path(__file__).resolve().parent.parent / "figures_en"
OUT_DIR.mkdir(parents=True, exist_ok=True)

PALETTE = {
    "proposed": "#0B5CAD",
    "proposed_light": "#8EC3F5",
    "secondary": "#0F766E",
    "secondary_light": "#99F6E4",
    "failure": "#B64040",
    "amber": "#B7791F",
    "neutral": "#6B7280",
    "grid": "#D7DEE8",
    "text": "#172033",
    "bg": "#FFFFFF",
    "panel_bg": "#F8FAFC",
}

def apply_style():
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "DejaVu Sans", "sans-serif"],
        "font.size": 8.8,
        "axes.labelsize": 9.0,
        "axes.titlesize": 9.8,
        "axes.linewidth": 0.9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": PALETTE["text"],
        "axes.labelcolor": PALETTE["text"],
        "xtick.labelsize": 8.0,
        "ytick.labelsize": 8.0,
        "legend.fontsize": 8.0,
        "legend.frameon": False,
        "grid.color": PALETTE["grid"],
        "grid.linewidth": 0.6,
        "grid.alpha": 0.85,
        "figure.facecolor": PALETTE["bg"],
        "axes.facecolor": PALETTE["bg"],
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })

def _box(ax, x, y, w, h, text, fc="#FFFFFF", ec="#0B5CAD", lw=1.2, tc="#172033", fontsize=7.8, bold=False, ls="-"):
    rect = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.015,rounding_size=0.025",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=3
    )
    ax.add_patch(rect)
    weight = "bold" if bold else "normal"
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fontsize, color=tc, fontweight=weight, zorder=4, linespacing=1.25)

def _arrow(ax, x1, y1, x2, y2, color="#172033", lw=1.1, ls="-"):
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle="-|>,head_width=0.22,head_length=0.35",
                        color=color, lw=lw, linestyle=ls),
        zorder=2
    )

def make_fig1():
    apply_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 4.7))
    for ax in (ax1, ax2):
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")

    # Left panel: Policy-Based (MAPPO-Geo-Sym)
    ax1.add_patch(patches.FancyBboxPatch((0.02, 0.02), 0.96, 0.96, boxstyle="round,pad=0.01,rounding_size=0.02",
                                         fc=PALETTE["panel_bg"], ec="#CBD5E1", lw=1.0, zorder=0))
    ax1.text(0.50, 0.94, "(a) Policy-Based Branch: MAPPO-Geo-Sym", ha="center", va="center",
             fontsize=9.6, fontweight="bold", color="#1B365D")

    ax1.add_patch(patches.FancyBboxPatch((0.05, 0.44), 0.90, 0.45, boxstyle="round,pad=0.01,rounding_size=0.02",
                                         fc="#EFF6FF", ec=PALETTE["proposed"], lw=1.0, ls="-", zorder=1))
    ax1.text(0.07, 0.86, "Decentralized Execution (Local Inference Only)", ha="left", va="center",
             fontsize=7.3, fontweight="bold", color=PALETTE["proposed"])

    _box(ax1, 0.07, 0.67, 0.35, 0.14, "Local Observation\n$o_i \\in \\mathbb{R}^{13 \\times 13 \\times 7}$",
         fc="#FFFFFF", ec=PALETTE["proposed"], fontsize=7.2)
    _box(ax1, 0.49, 0.67, 0.44, 0.14, "Parameter-Shared CNN Actor\n$7 \\to 32 \\to 32 \\to \\mathrm{FC}\\,256 \\to 21$",
         fc="#DBEAFE", ec=PALETTE["proposed"], fontsize=7.1, bold=True)
    _box(ax1, 0.49, 0.47, 0.44, 0.13, "Action Distribution\n$\\pi_\\theta(a_i \\mid o_i)$ (21 actions)",
         fc="#FFFFFF", ec=PALETTE["proposed"], fontsize=7.1)
    _arrow(ax1, 0.42, 0.74, 0.49, 0.74, PALETTE["proposed"])
    _arrow(ax1, 0.71, 0.67, 0.71, 0.60, PALETTE["proposed"])

    ax1.add_patch(patches.FancyBboxPatch((0.05, 0.05), 0.90, 0.35, boxstyle="round,pad=0.01,rounding_size=0.02",
                                         fc="#FFFBEB", ec=PALETTE["amber"], lw=1.0, ls="--", zorder=1))
    ax1.text(0.07, 0.37, "Training Only (CTDE & Auxiliary Guidance)", ha="left", va="center",
             fontsize=7.3, fontweight="bold", color=PALETTE["amber"])

    _box(ax1, 0.07, 0.21, 0.41, 0.125, "Central Critic $V_\\phi(o_i, s)$\nLocal $13{\\times}13$ + Global $9{\\times}9$",
         fc="#FFFFFF", ec=PALETTE["amber"], fontsize=7.0)
    _box(ax1, 0.52, 0.21, 0.41, 0.125, "Geometry Teacher (14 features)\nCE Imitation $\\lambda: 0.2 \\to 0$",
         fc="#FFFFFF", ec=PALETTE["amber"], fontsize=7.0)
    _box(ax1, 0.07, 0.07, 0.41, 0.105, "Curriculum v13 (15 / 35 / 65%)",
         fc="#FFFFFF", ec=PALETTE["neutral"], fontsize=7.0)
    _box(ax1, 0.52, 0.07, 0.41, 0.105, "SymPlay 50/50 (RED / BLUE)",
         fc="#FEF3C7", ec=PALETTE["amber"], fontsize=7.1, bold=True)
    _arrow(ax1, 0.245, 0.67, 0.245, 0.335, PALETTE["amber"], ls="--")
    _arrow(ax1, 0.725, 0.335, 0.725, 0.47, PALETTE["amber"], ls="--")

    # Right panel: Value-Based (QMIX-v19)
    ax2.add_patch(patches.FancyBboxPatch((0.02, 0.02), 0.96, 0.96, boxstyle="round,pad=0.01,rounding_size=0.02",
                                         fc=PALETTE["panel_bg"], ec="#CBD5E1", lw=1.0, zorder=0))
    ax2.text(0.50, 0.94, "(b) Value-Based Branch: QMIX-v19", ha="center", va="center",
             fontsize=9.6, fontweight="bold", color="#1B365D")

    ax2.add_patch(patches.FancyBboxPatch((0.05, 0.44), 0.90, 0.45, boxstyle="round,pad=0.01,rounding_size=0.02",
                                         fc="#F0FDFA", ec=PALETTE["secondary"], lw=1.0, ls="-", zorder=1))
    ax2.text(0.07, 0.86, "Decentralized Execution (Local Inference Only)", ha="left", va="center",
             fontsize=7.3, fontweight="bold", color=PALETTE["secondary"])

    _box(ax2, 0.07, 0.67, 0.39, 0.14, "33-dim Action Features\n+ 4Q CNN ($7\\to 16\\to 24\\to 32$)",
         fc="#FFFFFF", ec=PALETTE["secondary"], fontsize=7.0)
    _box(ax2, 0.52, 0.67, 0.41, 0.14, "Shared Dueling AgentQ\nValue + Adv + Aux $r_{\\mathrm{ind}}$",
         fc="#CCFBF1", ec=PALETTE["secondary"], fontsize=7.0, bold=True)
    _box(ax2, 0.52, 0.47, 0.41, 0.13, "Greedy Legal Action\n$\\arg\\max_{u_i} Q_i(\\tau_i, u_i)$",
         fc="#FFFFFF", ec=PALETTE["secondary"], fontsize=7.1)
    _arrow(ax2, 0.46, 0.74, 0.52, 0.74, PALETTE["secondary"])
    _arrow(ax2, 0.725, 0.67, 0.725, 0.60, PALETTE["secondary"])

    ax2.add_patch(patches.FancyBboxPatch((0.05, 0.05), 0.90, 0.35, boxstyle="round,pad=0.01,rounding_size=0.02",
                                         fc="#FFFBEB", ec=PALETTE["amber"], lw=1.0, ls="--", zorder=1))
    ax2.text(0.07, 0.37, "Training Only (QMIX CTDE & Selection)", ha="left", va="center",
             fontsize=7.3, fontweight="bold", color=PALETTE["amber"])

    _box(ax2, 0.07, 0.21, 0.44, 0.125, "Monotonic QMIX Mixer (IGM)\n$w_i \\in [0.80, 1.25],\\; b=0.10\\tanh V(s)$",
         fc="#FEF3C7", ec=PALETTE["amber"], fontsize=6.9, bold=True)
    _box(ax2, 0.55, 0.21, 0.38, 0.125, "3-Step Engagement Replay\n(6/24 casualty-prioritized)",
         fc="#FFFFFF", ec=PALETTE["amber"], fontsize=6.9)
    _box(ax2, 0.07, 0.07, 0.44, 0.105, "PFSP 4 Bots + SymPlay 60/40",
         fc="#FFFFFF", ec=PALETTE["neutral"], fontsize=7.0)
    _box(ax2, 0.55, 0.07, 0.38, 0.105, "Static Val + King-of-the-Hill",
         fc="#FFFFFF", ec=PALETTE["neutral"], fontsize=7.0)
    _arrow(ax2, 0.62, 0.47, 0.32, 0.335, PALETTE["amber"], ls="--")

    plt.tight_layout(pad=0.35)
    fig.savefig(OUT_DIR / "fig1_ctde_architectures_en.pdf", bbox_inches="tight")
    plt.close(fig)

def make_fig2():
    apply_style()
    stages = [
        "MAPPO\nBaseline",
        "Enemy-HP\nShaping",
        "Self-Play\n(55 min)",
        "Combat\nPreset",
        "v13\nCurriculum",
        "MAPPO-\nGeo",
        "MAPPO-\nGeo-Sym",
    ]
    hard = [0.353, 0.880, 0.088, 0.940, 0.956, 0.981, 0.965]
    transfer = [0.472, 0.000, 0.490, 0.658, 0.721, 0.964, 0.963]
    x = np.arange(len(stages))

    fig, ax = plt.subplots(figsize=(7.2, 3.2))
    ax.plot(x, hard, marker="o", ms=6.2, lw=2.0, color=PALETTE["proposed"], label="Hard → Hard ($S_B$)")
    ax.plot(x, transfer, marker="s", ms=5.8, lw=1.8, ls="--", color=PALETTE["secondary"], label="Easy → Hard Transfer ($S_B$)")

    ax.annotate("Single-setting trap:\nTransfer collapses to 0.000", xy=(1, 0.000), xytext=(0.10, 0.12),
                fontsize=7.3, color=PALETTE["failure"], fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PALETTE["failure"], lw=1.0))
    ax.annotate("Draw equilibrium\n(~70% draw rate)", xy=(2, 0.088), xytext=(2.35, 0.25),
                fontsize=7.3, color=PALETTE["failure"], fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PALETTE["failure"], lw=1.0))
    ax.annotate("Single-opponent peak\n(0.981 / 0.964)", xy=(5, 0.981), xytext=(4.15, 0.85),
                fontsize=7.3, color=PALETTE["proposed"], fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PALETTE["proposed"], lw=1.0))
    ax.annotate("Submitted: 0.965 / 0.963\n(#1/12 Round-Robin)", xy=(6, 0.965), xytext=(4.60, 0.51),
                fontsize=7.3, color=PALETTE["amber"], fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PALETTE["amber"], lw=1.0))

    ax.text(0, hard[0] - 0.045, f"{hard[0]:.3f}", ha="center", va="top", fontsize=7.2, color=PALETTE["proposed"])
    ax.text(0, transfer[0] + 0.032, f"{transfer[0]:.3f}", ha="center", va="bottom", fontsize=7.2, color=PALETTE["secondary"])
    ax.text(1, hard[1] + 0.030, f"{hard[1]:.3f}", ha="center", va="bottom", fontsize=7.2, color=PALETTE["proposed"])
    for xi in (3, 4, 5, 6):
        ax.text(xi, hard[xi] + 0.028, f"{hard[xi]:.3f}", ha="center", va="bottom", fontsize=7.2, color=PALETTE["proposed"])
    for xi in (3, 4):
        ax.text(xi, transfer[xi] - 0.050, f"{transfer[xi]:.3f}", ha="center", va="top", fontsize=7.2, color=PALETTE["secondary"])

    ax.set_xticks(x)
    ax.set_xticklabels(stages, fontsize=8.0)
    ax.set_ylim(-0.07, 1.10)
    ax.set_ylabel("Subtask A Score $S_B$ vs. Staff Base Policy")
    ax.set_title("Policy-Based Branch Trajectory Across Key Milestones (MAPPO → MAPPO-Geo-Sym)", fontweight="bold", color="#1B365D", pad=8)
    ax.grid(True, axis="y")
    ax.legend(loc="lower right", ncol=2)
    plt.tight_layout(pad=0.4)
    fig.savefig(OUT_DIR / "fig2_policy_evolution_en.pdf", bbox_inches="tight")
    plt.close(fig)

def make_fig3():
    apply_style()
    vers = ["v1", "v2", "v3", "v4", "v5.5", "v6", "v7", "v8", "v9", "v10",
            "v11", "v12", "v13", "v14", "v15", "v16", "v17", "v18", "v19"]
    hard = [0.7323, 0.4346, 0.8274, 0.9428, 0.8935, 0.5589, 0.7701, 0.9610, 0.5906, 0.7065,
            0.9300, 0.9371, 0.9578, 0.9412, 0.9371, 0.9522, 0.9528, 0.9500, 0.9506]
    trans = [0.7218, 0.5163, 0.8559, 0.9042, 0.6949, 0.6444, 0.6659, 0.7785, 0.8435, 0.5771,
             0.9111, 0.9338, 0.8749, 0.9433, 0.9514, 0.9496, 0.9509, 0.9508, 0.9506]
    x = np.arange(len(vers))

    fig, ax = plt.subplots(figsize=(7.4, 3.45))
    ax.axvspan(-0.5, 3.5, color="#EFF6FF", alpha=0.8, zorder=0)
    ax.axvspan(3.5, 9.5, color="#FEF2F2", alpha=0.65, zorder=0)
    ax.axvspan(9.5, 16.5, color="#F0FDFA", alpha=0.75, zorder=0)
    ax.axvspan(16.5, 18.5, color="#FFFBEB", alpha=0.85, zorder=0)

    ax.text(1.5, 1.045, "Phase 1: Geo & Replay", ha="center", va="center", fontsize=7.5, fontweight="bold", color=PALETTE["proposed"])
    ax.text(6.5, 1.045, "Phase 2: Exploration Traps", ha="center", va="center", fontsize=7.5, fontweight="bold", color=PALETTE["failure"])
    ax.text(13.0, 1.045, "Phase 3: Dueling VDN & SymPlay", ha="center", va="center", fontsize=7.5, fontweight="bold", color=PALETTE["secondary"])
    ax.text(17.5, 1.045, "Phase 4: QMIX", ha="center", va="center", fontsize=7.5, fontweight="bold", color=PALETTE["amber"])

    ax.plot(x, hard, marker="o", ms=4.8, lw=1.9, color=PALETTE["proposed"], label="Hard → Hard ($S_B$)")
    ax.plot(x, trans, marker="s", ms=4.4, lw=1.6, ls="--", color=PALETTE["secondary"], label="Easy → Hard Transfer ($S_B$)")

    ax.annotate("v2: Forced early retreat\n(0.435)", xy=(1, 0.4346), xytext=(0.25, 0.31),
                fontsize=7.0, color=PALETTE["failure"],
                arrowprops=dict(arrowstyle="->", color=PALETTE["failure"], lw=0.9))
    ax.annotate("v4: Engagement\nReplay (0.943)", xy=(3, 0.9428), xytext=(1.15, 0.955),
                fontsize=7.0, color=PALETTE["proposed"], fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PALETTE["proposed"], lw=0.9))
    ax.annotate("v6: Hard opp. switch\n(0.559)", xy=(5, 0.5589), xytext=(4.1, 0.38),
                fontsize=7.0, color=PALETTE["failure"],
                arrowprops=dict(arrowstyle="->", color=PALETTE["failure"], lw=0.9))
    ax.annotate("v9: Top-3 Q\n(0.591)", xy=(8, 0.5906), xytext=(7.1, 0.42),
                fontsize=7.0, color=PALETTE["failure"],
                arrowprops=dict(arrowstyle="->", color=PALETTE["failure"], lw=0.9))
    ax.annotate("v10: 21x Spatial-Q\n(Transfer 0.577)", xy=(9, 0.5771), xytext=(8.6, 0.32),
                fontsize=7.0, color=PALETTE["failure"],
                arrowprops=dict(arrowstyle="->", color=PALETTE["failure"], lw=0.9))
    ax.annotate("v17: VDN Peak\n(0.953)", xy=(16, 0.9528), xytext=(14.2, 0.78),
                fontsize=7.0, color=PALETTE["secondary"], fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PALETTE["secondary"], lw=0.9))
    ax.annotate("v19: Final QMIX\n100% kill, <40 steps", xy=(18, 0.9506), xytext=(15.1, 0.64),
                fontsize=7.1, color=PALETTE["amber"], fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PALETTE["amber"], lw=1.0))

    ax.set_xticks(x)
    ax.set_xticklabels(vers, fontsize=7.6)
    ax.set_ylim(0.25, 1.10)
    ax.set_ylabel("Subtask A Score $S_B$ vs. Staff Base Policy")
    ax.set_title("Value-Based Branch Evolution Across 19 Versions (VDN v1→v17 to QMIX CTDE v18→v19)", fontweight="bold", color="#1B365D", pad=8)
    ax.grid(True, axis="y")
    ax.legend(loc="lower right", ncol=2)
    plt.tight_layout(pad=0.4)
    fig.savefig(OUT_DIR / "fig3_value_evolution_en.pdf", bbox_inches="tight")
    plt.close(fig)

def make_fig4():
    apply_style()
    models = ["MAPPO-Geo", "MAPPO-Geo-Sym", "VDN-v17", "QMIX-v19"]
    sb_hh = [0.9806, 0.9647, 0.9528, 0.9506]
    sb_eh = [0.9643, 0.9630, 0.9509, 0.9506]
    death_hh = [17.75, 33.14, 47.14, 49.36]
    death_eh = [32.59, 36.12, 48.99, 49.38]
    len_hh = [260.7, 315.0, 50.7, 38.3]
    len_eh = [368.2, 212.0, 67.2, 39.9]

    x = np.arange(len(models))
    w = 0.34

    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(7.6, 2.85))

    b1 = ax1.bar(x - w/2, sb_hh, w, color=PALETTE["proposed"], label="Hard→Hard")
    b2 = ax1.bar(x + w/2, sb_eh, w, color=PALETTE["secondary"], label="Easy→Hard")
    ax1.set_ylim(0.92, 1.00)
    ax1.set_xticks(x)
    ax1.set_xticklabels(models, rotation=18, ha="right", fontsize=7.4)
    ax1.set_ylabel("Score $S_B$ (axis starts at 0.92)")
    ax1.set_title("(a) $S_B$ Score vs. Base", fontweight="bold", color="#1B365D")
    ax1.grid(True, axis="y")
    for b in list(b1) + list(b2):
        ax1.text(b.get_x() + b.get_width()/2, b.get_height() + 0.0015, f"{b.get_height():.3f}",
                 ha="center", va="bottom", fontsize=6.4, rotation=90)

    b3 = ax2.bar(x - w/2, death_hh, w, color=PALETTE["proposed"], label="Hard→Hard")
    b4 = ax2.bar(x + w/2, death_eh, w, color=PALETTE["secondary"], label="Easy→Hard")
    ax2.set_ylim(0, 64)
    ax2.set_xticks(x)
    ax2.set_xticklabels(models, rotation=18, ha="right", fontsize=7.4)
    ax2.set_ylabel("Death Rate (%)")
    ax2.set_title("(b) Casualty Rate (%)", fontweight="bold", color="#1B365D")
    ax2.grid(True, axis="y")
    for b in list(b3) + list(b4):
        ax2.text(b.get_x() + b.get_width()/2, b.get_height() + 1.1, f"{b.get_height():.1f}",
                 ha="center", va="bottom", fontsize=6.4, rotation=90)

    b5 = ax3.bar(x - w/2, len_hh, w, color=PALETTE["proposed"], label="Hard→Hard")
    b6 = ax3.bar(x + w/2, len_eh, w, color=PALETTE["secondary"], label="Easy→Hard")
    ax3.set_ylim(0, 425)
    ax3.set_xticks(x)
    ax3.set_xticklabels(models, rotation=18, ha="right", fontsize=7.4)
    ax3.set_ylabel("Mean Episode Length")
    ax3.set_title("(c) Episode Duration (steps)", fontweight="bold", color="#1B365D")
    ax3.grid(True, axis="y")
    for b in list(b5) + list(b6):
        ax3.text(b.get_x() + b.get_width()/2, b.get_height() + 6, f"{b.get_height():.0f}",
                 ha="center", va="bottom", fontsize=6.4)

    handles, labels = ax1.get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 1.03), ncol=2, frameon=False)
    plt.tight_layout(rect=[0, 0, 1, 0.94], pad=0.45)
    fig.savefig(OUT_DIR / "fig4_subtaskA_comparison_en.pdf", bbox_inches="tight")
    plt.close(fig)

def make_fig5():
    apply_style()
    names = [
        "mappo_geo_sym",
        "mappo_geo_imit03",
        "qmix_v19",
        "mappo_geo_sym_floor",
        "ippo_geo_combat",
        "mappo_heur13c_combat",
        "ippo_geo",
        "mappo_geo_combat",
        "mappo_geo",
        "qtran_floor_b16",
        "maddpg_selfplay",
        "vdn_geo_shaping",
    ]
    short_names = [
        "1. MAPPO-Geo-Sym*",
        "2. MAPPO-Geo-Imit03",
        "3. QMIX-v19*",
        "4. MAPPO-Sym-Floor",
        "5. IPPO-Geo-Combat",
        "6. MAPPO-Heur13c",
        "7. IPPO-Geo",
        "8. MAPPO-Geo-Combat",
        "9. MAPPO-Geo",
        "10. QTRAN-Floor-b16",
        "11. MADDPG-SelfPlay",
        "12. VDN-Geo-Shaping",
    ]
    orig_order = [
        "mappo_geo", "qtran_floor_b16", "mappo_geo_combat", "maddpg_selfplay",
        "vdn_geo_shaping", "mappo_geo_sym", "mappo_geo_imit03", "ippo_geo_combat",
        "ippo_geo", "mappo_heur13c_combat", "qmix_v19", "mappo_geo_sym_floor"
    ]
    raw_mat = [
        [np.nan, 0.36, 0.44, 0.95, 0.91, 0.10, 0.21, 0.44, 0.51, 0.58, 0.31, 0.39],
        [0.64, np.nan, 0.71, 0.93, 0.95, 0.23, 0.19, 0.62, 0.51, 0.09, 0.08, 0.20],
        [0.56, 0.29, np.nan, 0.95, 0.92, 0.23, 0.35, 0.26, 0.31, 0.65, 0.68, 0.36],
        [0.05, 0.07, 0.05, np.nan, 0.87, 0.03, 0.04, 0.03, 0.05, 0.04, 0.04, 0.05],
        [0.09, 0.05, 0.08, 0.13, np.nan, 0.09, 0.09, 0.09, 0.42, 0.09, 0.09, 0.09],
        [0.90, 0.77, 0.77, 0.97, 0.91, np.nan, 0.66, 0.54, 0.70, 0.82, 0.54, 0.63],
        [0.79, 0.81, 0.65, 0.96, 0.91, 0.34, np.nan, 0.50, 0.78, 0.64, 0.71, 0.71],
        [0.56, 0.38, 0.74, 0.97, 0.91, 0.46, 0.50, np.nan, 0.39, 0.57, 0.16, 0.64],
        [0.49, 0.49, 0.69, 0.95, 0.58, 0.30, 0.22, 0.61, np.nan, 0.53, 0.44, 0.39],
        [0.42, 0.91, 0.35, 0.96, 0.91, 0.18, 0.36, 0.43, 0.47, np.nan, 0.56, 0.43],
        [0.69, 0.92, 0.32, 0.96, 0.91, 0.46, 0.29, 0.84, 0.56, 0.44, np.nan, 0.73],
        [0.61, 0.80, 0.64, 0.95, 0.91, 0.37, 0.29, 0.36, 0.61, 0.57, 0.27, np.nan],
    ]
    idx_map = [orig_order.index(n) for n in names]
    mat = np.array([[raw_mat[i][j] for j in idx_map] for i in idx_map])
    mean_sb = [0.746, 0.710, 0.648, 0.581, 0.571, 0.545, 0.518, 0.504, 0.472, 0.468, 0.120, 0.117]

    cmap = LinearSegmentedColormap.from_list("rb_cb", ["#B64040", "#F8FAFC", "#0B5CAD"])
    cmap.set_bad("#E5E7EB")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.85), gridspec_kw={"width_ratios": [1.55, 1.0]})

    ax1.imshow(mat, cmap=cmap, vmin=0.0, vmax=1.0, aspect="auto")
    ax1.set_xticks(np.arange(12))
    ax1.set_xticklabels([str(i+1) for i in range(12)], fontsize=7.5)
    ax1.set_yticks(np.arange(12))
    ax1.set_yticklabels(short_names, fontsize=7.3)
    ax1.set_xlabel("Opponent Rank (Col 1–12)")
    ax1.set_title("(a) Pairwise $S_B$ Matrix (50 games/pair)", fontweight="bold", color="#1B365D")
    for s in ("top", "right", "left", "bottom"):
        ax1.spines[s].set_visible(False)

    for i in range(12):
        for j in range(12):
            v = mat[i, j]
            if np.isnan(v):
                ax1.text(j, i, "—", ha="center", va="center", fontsize=6.5, color="#6B7280")
            else:
                tc = "#FFFFFF" if (v >= 0.75 or v <= 0.22) else "#172033"
                ax1.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=5.8, color=tc)

    y = np.arange(12)
    colors = []
    for n in names:
        if n == "mappo_geo_sym":
            colors.append(PALETTE["proposed"])
        elif n == "qmix_v19":
            colors.append(PALETTE["secondary"])
        elif n == "mappo_geo":
            colors.append(PALETTE["amber"])
        else:
            colors.append("#94A3B8")

    bars = ax2.barh(y, mean_sb, color=colors, height=0.70)
    ax2.invert_yaxis()
    ax2.set_yticks(y)
    ax2.set_yticklabels([f"#{i+1}" for i in range(12)], fontsize=7.4)
    ax2.set_xlim(0, 0.88)
    ax2.axvline(0.50, color=PALETTE["neutral"], ls=":", lw=1.0)
    ax2.set_xlabel("Mean $S_B$ Across 11 Opponents (550 games)")
    ax2.set_title("(b) Adversarial Ranking", fontweight="bold", color="#1B365D")
    ax2.grid(True, axis="x")
    for b, val in zip(bars, mean_sb):
        ax2.text(val + 0.015, b.get_y() + b.get_height()/2, f"{val:.3f}",
                 ha="left", va="center", fontsize=7.0, fontweight="bold" if val > 0.64 else "normal",
                 color="#172033")

    plt.tight_layout(pad=0.45)
    fig.savefig(OUT_DIR / "fig5_tournament_12x12_en.pdf", bbox_inches="tight")
    plt.close(fig)

if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    make_fig5()
    print("Generated 5 English vector PDF figures in", OUT_DIR)
