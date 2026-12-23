
from Bio.Seq import Seq
from Bio.Restriction import EcoRI, BamHI, HindIII, PstI, HaeIII
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

ENZYMES = [EcoRI, BamHI, HindIII, PstI, HaeIII]


def validate_sequence(sequence):
    sequence = "".join(sequence.upper().split())

    if not sequence:
        raise ValueError("Please enter a DNA sequence.")

    if any(base not in "ATGC" for base in sequence):
        raise ValueError("Only A, T, G and C are allowed.")

    return sequence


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
            "Cut Positions": ", ".join(map(str, positions)) if positions else "No site"
        })

        fragment_results.append({
            "Enzyme": enzyme.__name__,
            "Fragment Sizes (bp)": ", ".join(
                str(len(fragment)) for fragment in fragments
            )
        })

    return pd.DataFrame(site_results), pd.DataFrame(fragment_results)


def analyse_circular_restriction(sequence):
    """Analyse combined digestion of circular DNA."""

    sequence = validate_sequence(sequence)
    dna = Seq(sequence)

    site_results = []

    for enzyme in ENZYMES:
        positions = enzyme.search(dna, linear=False)

        for position in positions:
            site_results.append({
                "Enzyme": enzyme.__name__,
                "Recognition Site": str(enzyme.site),
                "Site Position": position
            })

    # Digest circular DNA with the first enzyme.
    fragments = list(ENZYMES[0].catalyse(dna, linear=False))

    # Digest the resulting fragments with the remaining enzymes.
    for enzyme in ENZYMES[1:]:
        new_fragments = []

        for fragment in fragments:
            new_fragments.extend(
                enzyme.catalyse(fragment, linear=True)
            )

        fragments = new_fragments

    fragment_table = pd.DataFrame({
        "Fragment": range(1, len(fragments) + 1),
        "Fragment Size (bp)": [len(fragment) for fragment in fragments]
    })

    site_table = pd.DataFrame(
        site_results,
        columns=["Enzyme", "Recognition Site", "Site Position"]
    )

    return site_table, fragment_table


def create_linear_map(sequence, site_table):
    """Create a linear DNA restriction site map."""

    length = len(sequence)
    fig, ax = plt.subplots(figsize=(10, 3))

    ax.plot([0, length], [0, 0], linewidth=3)

    colors = ["red", "blue", "green", "purple", "orange"]

    for i, row in site_table.iterrows():
        if row["Cut Positions"] == "No site":
            continue

        for position in map(int, row["Cut Positions"].split(", ")):
            ax.scatter(position, 0, color=colors[i], s=65)
            ax.annotate(
                row["Enzyme"],
                (position, 0.05),
                ha="center",
                fontsize=8
            )

    ax.set_xlim(0, length)
    ax.set_title("Linear DNA Restriction Map")
    ax.set_xlabel("Position (bp)")
    ax.set_yticks([])
    fig.tight_layout()

    return fig


def create_circular_map(sequence, site_table):
    """Create a circular DNA restriction site map."""

    length = len(sequence)
    fig, ax = plt.subplots(figsize=(7, 7))

    circle = plt.Circle((0, 0), 1, fill=False, linewidth=3)
    ax.add_patch(circle)

    colors = {
        "EcoRI": "red",
        "BamHI": "blue",
        "HindIII": "green",
        "PstI": "purple",
        "HaeIII": "orange"
    }

    for _, row in site_table.iterrows():
        angle = 2 * np.pi * (row["Site Position"] % length) / length

        x1, y1 = np.cos(angle), np.sin(angle)
        x2, y2 = 1.15 * x1, 1.15 * y1

        ax.plot(
            [x1, x2], [y1, y2],
            color=colors[row["Enzyme"]],
            linewidth=2
        )

        ax.text(
            1.35 * x1, 1.35 * y1,
            row["Enzyme"],
            ha="center",
            va="center",
            fontsize=9
        )

    ax.set_title("Circular DNA Restriction Map")
    ax.set_aspect("equal")
    ax.axis("off")
    fig.tight_layout()

    return fig
