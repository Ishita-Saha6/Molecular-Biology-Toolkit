
def analyse_dna(sequence):

    sequence = sequence.upper()
    sequence = "".join(sequence.split())

    if not sequence:
        raise ValueError("Please enter a DNA sequence.")

    if any(base not in "ATGC" for base in sequence):
        raise ValueError("Only A, T, G and C are allowed.")

    length = len(sequence)

    counts = {
        "A": sequence.count("A"),
        "T": sequence.count("T"),
        "G": sequence.count("G"),
        "C": sequence.count("C")
    }

    gc_content = ((counts["G"] + counts["C"]) / length) * 100
    at_content = ((counts["A"] + counts["T"]) / length) * 100

    return {
        "Length": length,
        "A": counts["A"],
        "T": counts["T"],
        "G": counts["G"],
        "C": counts["C"],
        "GC Percentage": round(gc_content, 2),
        "AT Percentage": round(at_content, 2)
    }
