"""Generate the schematic and exact theorem-bound plot used in the paper."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

OUT = Path(__file__).resolve().parent
BLUE = "#0072B2"
ORANGE = "#D55E00"
GREEN = "#009E73"
INK = "#242424"
MID = "#76818A"
LIGHT = "#D4DCE1"
PALE = "#E8F2F8"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "mathtext.fontset": "stix",
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "axes.unicode_minus": False,
    }
)


def setup_schematic() -> None:
    fig, ax = plt.subplots(figsize=(8.2, 4.55))
    ax.set_xlim(-0.65, 7.35)
    ax.set_ylim(-0.65, 3.85)
    ax.set_aspect("equal")
    ax.axis("off")

    # Nearest-neighbor hopping bonds on a four-by-four piece of the torus.
    for y in range(4):
        for x in range(3):
            ax.plot((x, x + 1), (y, y), color=LIGHT, linewidth=2.0, zorder=1)
    for x in range(4):
        for y in range(3):
            ax.plot((x, x), (y, y + 1), color=LIGHT, linewidth=2.0, zorder=1)
    for y in range(4):
        for x in range(4):
            ax.add_patch(Circle((x, y), 0.055, facecolor=INK, edgecolor=INK, linewidth=0.3, zorder=3))

    # Opposite edges are identified; these outside arrows denote the wraps.
    ax.add_patch(
        FancyArrowPatch(
            (0, 3.35),
            (3, 3.35),
            arrowstyle="<->",
            mutation_scale=10,
            linewidth=1.3,
            linestyle=(0, (3, 2)),
            color=BLUE,
            connectionstyle="arc3,rad=0.0",
            zorder=0,
        )
    )
    ax.add_patch(
        FancyArrowPatch(
            (3.35, 0),
            (3.35, 3),
            arrowstyle="<->",
            mutation_scale=10,
            linewidth=1.3,
            linestyle=(0, (3, 2)),
            color=BLUE,
            connectionstyle="arc3,rad=0.0",
            zorder=0,
        )
    )
    ax.text(1.5, 3.50, "periodic wrap", ha="center", va="bottom", color=BLUE, fontsize=8)
    ax.text(3.52, 1.5, "periodic\nwrap", ha="left", va="center", color=BLUE, fontsize=8)

    # Two sites mark the equal-time on-site pair correlator.
    x_site = (0, 1)
    y_site = (3, 2)
    ax.plot(
        (x_site[0], y_site[0]),
        (x_site[1], y_site[1]),
        color=ORANGE,
        linewidth=1.5,
        linestyle=(0, (2, 2)),
        alpha=0.85,
        zorder=2,
    )
    for (x, y), color, label, offset in (
        (x_site, ORANGE, r"$x$", (-0.21, 0.22)),
        (y_site, GREEN, r"$y$", (0.16, 0.22)),
    ):
        ax.add_patch(Circle((x, y), 0.17, facecolor="white", edgecolor=color, linewidth=2.0, zorder=4))
        ax.add_patch(Circle((x, y), 0.065, facecolor=color, edgecolor=color, linewidth=0.5, zorder=5))
        ax.text(x + offset[0], y + offset[1], label, color=color, fontsize=10, weight="bold", zorder=6)

    # The local oscillator bank is shown once and is repeated at every site.
    ax.text(4.30, 3.35, "At each site", fontsize=10, weight="bold", color=INK, ha="left")
    ax.text(4.30, 3.05, r"$R$ independent optical modes", fontsize=9, color=INK, ha="left")
    ax.add_patch(Circle((5.55, 2.55), 0.13, facecolor=INK, edgecolor=INK, zorder=3))
    ax.text(5.55, 2.55, r"$i$", color="white", ha="center", va="center", fontsize=8, zorder=4)
    mode_x = (4.80, 5.55, 6.30)
    for center in mode_x:
        ax.plot((5.55, center), (2.42, 2.08), color=MID, linewidth=1.0, zorder=1)
        spring_y = [2.08, 1.98, 1.88, 1.78, 1.68]
        spring_x = [center, center + 0.09, center - 0.09, center + 0.09, center]
        ax.plot(spring_x, spring_y, color=MID, linewidth=1.1, zorder=2)
        ax.add_patch(Circle((center, 1.53), 0.14, facecolor=PALE, edgecolor=BLUE, linewidth=1.3, zorder=3))
    ax.text(4.80, 1.22, r"$\Omega_1$", color=INK, fontsize=8, ha="center")
    ax.text(5.55, 1.22, r"$\Omega_2$", color=INK, fontsize=8, ha="center")
    ax.text(6.30, 1.22, r"$\cdots\;\Omega_R$", color=INK, fontsize=8, ha="center")
    ax.text(5.55, 0.84, "same independent set at every site", color=MID, fontsize=8, ha="center")

    # Compact key for the electronic part and the marked correlation.
    ax.plot((4.30, 4.82), (0.10, 0.10), color=LIGHT, linewidth=2.0)
    ax.text(4.98, 0.10, r"nearest-neighbor hopping $t$", color=INK, fontsize=8, va="center")
    ax.plot((4.30, 4.82), (-0.30, -0.30), color=ORANGE, linewidth=1.5, linestyle=(0, (2, 2)))
    ax.text(4.98, -0.30, r"marked pair sites: $\langle\Delta_x^\dagger\Delta_y\rangle$", color=INK, fontsize=8, va="center")

    fig.tight_layout(pad=0.4)
    fig.savefig(OUT / "holstein_setup.pdf", bbox_inches="tight")
    fig.savefig(OUT / "holstein_setup.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def pair_bound_plot() -> None:
    distances = list(range(1, 9))
    values = [(240 / 59) * (5 / 64) ** distance for distance in distances]

    fig, ax = plt.subplots(figsize=(7.2, 4.25))
    ax.semilogy(
        distances,
        values,
        color=BLUE,
        linewidth=2.0,
        marker="o",
        markersize=5.2,
        markerfacecolor=ORANGE,
        markeredgecolor=ORANGE,
        markeredgewidth=0.8,
    )
    ax.set_xlim(0.7, 8.3)
    ax.set_ylim(1e-9, 1)
    ax.set_xticks(distances)
    ax.set_xlabel(r"Graph distance $d_\Lambda(x,y)$", labelpad=7)
    ax.set_ylabel(r"Analytical upper bound $B(d)$", labelpad=8)
    ax.grid(axis="y", which="major", color=LIGHT, linewidth=0.7)
    ax.grid(axis="x", which="major", color=LIGHT, linewidth=0.45, alpha=0.6)
    ax.tick_params(axis="both", which="major", labelsize=8.5, length=3.5, color=MID)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color(MID)
    ax.spines["bottom"].set_color(MID)
    ax.text(
        0.98,
        0.96,
        r"$B(d)=\frac{240}{59}\left(\frac{5}{64}\right)^d$",
        transform=ax.transAxes,
        ha="right",
        va="top",
        fontsize=10,
        color=INK,
        bbox={"boxstyle": "round,pad=0.28", "facecolor": "white", "edgecolor": LIGHT, "linewidth": 0.7},
    )
    fig.tight_layout(pad=1.0)
    fig.savefig(OUT / "pair_bound.pdf", bbox_inches="tight")
    fig.savefig(OUT / "pair_bound.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    setup_schematic()
    pair_bound_plot()
