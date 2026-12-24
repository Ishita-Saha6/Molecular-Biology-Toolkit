from Bio.Seq import Seq
from Bio.Restriction import EcoRI, BamHI, HindIII, PstI, HaeIII
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


# --------------------------------------------------
# ENZYME SETTINGS
# --------------------------------------------------

ENZYMES = [EcoRI, BamHI, HindIII, PstI, HaeIII]

ENZYME_COLORS = {
    "EcoRI": "#20C9B0",
    "BamHI": "#5795F5",
    "HindIII": "#A77BEB",
    "PstI": "#F0A444",
    "HaeIII": "#F16B88"
}

ENZYME_LABELS = {
    "EcoRI": "E",
    "BamHI": "B",
    "HindIII": "H",
    "PstI": "P",
    "HaeIII": "Ha"
}

BACKGROUND = "#0B1F33"
TEXT_COLOR = "#FFFFFF"
DNA_COLOR = "#DCE8F2"


# --------------------------------------------------
# SEQUENCE VALIDATION
# --------------------------------------------------

def validate_sequence(sequence):

    sequence = "".join(sequence.upper().split())

    if not sequence:
        raise ValueError("Please enter a DNA sequence.")

    if any(base not in "ATGC" for base in sequence):
        raise ValueError("Only A, T, G and C are allowed.")

    return sequence


# --------------------------------------------------
# LINEAR DNA ANALYSIS
# --------------------------------------------------

def analyse_restriction(sequence):
    """Analyse individual enzyme digestions of linear DNA."""

    sequence = validate_sequence(sequence)
    dna = Seq(sequence)

    site_results = []
    fragment_results = []

    for enzyme in ENZYMES:

        positions = enzyme.search(dna, linear=True)
        fragments = enzyme.catalyse(dna, linear=True)

        site_results.append({
            "Enzyme": enzyme.__name__,
            "Recognition Site": str(enzyme.site),
            "Cut Positions": (
                ", ".join(map(str, positions))
                if positions else "No site"
            )
        })

        fragment_results.append({
            "Enzyme": enzyme.__name__,
            "Fragment Sizes (bp)": ", ".join(
                str(len(fragment)) for fragment in fragments
            )
        })

    return (
        pd.DataFrame(site_results),
        pd.DataFrame(fragment_results)
    )


# --------------------------------------------------
# CIRCULAR DNA ANALYSIS
# --------------------------------------------------

def analyse_circular_restriction(sequence):
    """Analyse combined digestion of circular DNA."""

    sequence = validate_sequence(sequence)
    dna = Seq(sequence)
    length = len(sequence)

    site_results = []
    all_positions = set()

    for enzyme in ENZYMES:

        positions = enzyme.search(dna, linear=False)

        for position in positions:

            cut_position = position % length
            all_positions.add(cut_position)

            site_results.append({
                "Enzyme": enzyme.__name__,
                "Recognition Site": str(enzyme.site),
                "Site Position": position
            })

    sorted_positions = sorted(all_positions)

    if not sorted_positions:

        fragment_sizes = [length]

    else:

        fragment_sizes = [
            sorted_positions[i + 1] - sorted_positions[i]
            for i in range(len(sorted_positions) - 1)
        ]

        fragment_sizes.append(
            length - sorted_positions[-1] + sorted_positions[0]
        )

    assert sum(fragment_sizes) == length, (
        "Fragment sizes do not match DNA length."
    )

    fragment_table = pd.DataFrame({
        "Fragment": range(1, len(fragment_sizes) + 1),
        "Fragment Size (bp)": fragment_sizes
    })

    site_table = pd.DataFrame(
        site_results,
        columns=[
            "Enzyme",
            "Recognition Site",
            "Site Position"
        ]
    )

    return site_table, fragment_table


# --------------------------------------------------
# ENZYME LEGEND
# --------------------------------------------------

def add_enzyme_legend(fig):

    handles = []

    for enzyme, color in ENZYME_COLORS.items():

        handles.append(
            plt.Line2D(
                [0], [0],
                marker="o",
                color="none",
                markerfacecolor=color,
                markeredgecolor=color,
                markersize=8,
                label=f"{ENZYME_LABELS[enzyme]} - {enzyme}"
            )
        )

    fig.legend(
        handles=handles,
        loc="lower center",
        ncol=3,
        frameon=False,
        labelcolor=TEXT_COLOR,
        fontsize=9
    )


# --------------------------------------------------
# LINEAR RESTRICTION MAP
# --------------------------------------------------

def create_linear_map(sequence, site_table):
    """Create a colourful linear DNA restriction map."""

    length = len(sequence)

    fig, ax = plt.subplots(figsize=(12, 4.5))

    fig.patch.set_facecolor(BACKGROUND)
    ax.set_facecolor(BACKGROUND)

    # DNA backbone
    ax.plot(
        [0, length],
        [0, 0],
        color=DNA_COLOR,
        linewidth=4,
        solid_capstyle="round"
    )

    label_counts = {}

    for _, row in site_table.iterrows():

        enzyme = row["Enzyme"]
        color = ENZYME_COLORS[enzyme]

        if row["Cut Positions"] == "No site":
            continue

        positions = [
            int(p.strip())
            for p in row["Cut Positions"].split(",")
        ]

        for position in positions:

            label_counts[position] = (
                label_counts.get(position, 0) + 1
            )

            lane = (label_counts[position] - 1) % 3

            ax.scatter(
                position,
                0,
                color=color,
                s=85,
                zorder=5
            )

            label_y = 0.25 + lane * 0.30

            # Alternate label alignment
            alignment = "left" if lane == 1 else "center"

            ax.annotate(
                f"{ENZYME_LABELS[enzyme]} ({position})",
                xy=(position, 0),
                xytext=(position, label_y),
                color=color,
                fontsize=8,
                ha=alignment,
                arrowprops={
                    "arrowstyle": "-",
                    "color": color,
                    "linewidth": 0.8
                }
            )

    ax.set_xlim(0, length)
    ax.set_ylim(-0.3, 1.25)

    ax.set_title(
        "Linear DNA Restriction Map",
        color=TEXT_COLOR,
        fontsize=14,
        pad=15
    )

    ax.set_xlabel(
        "Position (bp)",
        color=TEXT_COLOR
    )

    ax.set_yticks([])
    ax.tick_params(axis="x", colors=TEXT_COLOR)

    for spine in ax.spines.values():
        spine.set_visible(False)

    add_enzyme_legend(fig)

    fig.tight_layout(rect=[0, 0.15, 1, 1])

    return fig
# --------------------------------------------------
# CIRCULAR RESTRICTION MAP
# --------------------------------------------------

def create_circular_map(sequence, site_table):
    """Create a colourful circular DNA restriction map."""

    length = len(sequence)

    fig, ax = plt.subplots(figsize=(6, 6))

    fig.patch.set_facecolor(BACKGROUND)
    ax.set_facecolor(BACKGROUND)

    # DNA circle
    circle = plt.Circle(
        (0, 0),
        1,
        fill=False,
        color=DNA_COLOR,
        linewidth=4
    )

    ax.add_patch(circle)

    # Keep track of label positions
    label_counts = {}

    for _, row in site_table.iterrows():

        enzyme = row["Enzyme"]
        position = int(row["Site Position"]) % length

        color = ENZYME_COLORS[enzyme]
        angle = 2 * np.pi * position / length

        x1 = np.cos(angle)
        y1 = np.sin(angle)

        x2 = 1.10 * x1
        y2 = 1.10 * y1

        ax.plot(
            [x1, x2],
            [y1, y2],
            color=color,
            linewidth=2.5
        )

        # Divide labels into angular groups
        angle_key = round(angle / (np.pi / 12))

        label_counts[angle_key] = label_counts.get(angle_key, 0) + 1

        offset = label_counts[angle_key] * 0.16

        label_x = (1.30 + offset) * x1
        label_y = (1.30 + offset) * y1

        ax.annotate(
            f"{ENZYME_LABELS[enzyme]} ({position})",
            xy=(x2, y2),
            xytext=(label_x, label_y),
            color=color,
            fontsize=8,
            ha="center",
            va="center",
            arrowprops={
                "arrowstyle": "-",
                "color": color,
                "linewidth": 0.8
            }
        )

    ax.set_title(
        "Circular DNA Restriction Map",
        color=TEXT_COLOR,
        fontsize=14,
        pad=20
    )

    ax.set_aspect("equal")
    ax.set_xlim(-1.85, 1.85)
    ax.set_ylim(-1.85, 1.85)
    ax.axis("off")

    add_enzyme_legend(fig)

    fig.tight_layout(rect=[0, 0.12, 1, 1])

    return fig
