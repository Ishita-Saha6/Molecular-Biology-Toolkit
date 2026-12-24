from Bio.Align import PairwiseAligner
import pandas as pd


# --------------------------------------------------
# SEQUENCE VALIDATION
# --------------------------------------------------

def clean_sequence(sequence):

    sequence = "".join(sequence.upper().split())

    if not sequence:
        raise ValueError("Both DNA sequences are required.")

    if any(base not in "ATGC" for base in sequence):
        raise ValueError("Only A, T, G and C are allowed.")

    return sequence


# --------------------------------------------------
# ALIGNMENT SETTINGS
# --------------------------------------------------

def create_aligner():

    aligner = PairwiseAligner()

    aligner.mode = "global"
    aligner.match_score = 2
    aligner.mismatch_score = -1
    aligner.open_gap_score = -2
    aligner.extend_gap_score = -0.5

    return aligner


# --------------------------------------------------
# MUTATION DETECTION
# --------------------------------------------------

def detect_mutations(reference, query):

    reference = clean_sequence(reference)
    query = clean_sequence(query)

    aligner = create_aligner()

    alignment = aligner.align(reference, query)[0]
    coordinates = alignment.coordinates

    results = []

    for i in range(coordinates.shape[1] - 1):

        r1, r2 = coordinates[0, i:i+2]
        q1, q2 = coordinates[1, i:i+2]

        ref_part = reference[r1:r2]
        query_part = query[q1:q2]

        # Substitution
        if r2 > r1 and q2 > q1:

            for j, (r, q) in enumerate(zip(ref_part, query_part)):

                if r != q:

                    results.append({
                        "Mutation Type": "Substitution",
                        "Position": r1 + j + 1,
                        "Reference": r,
                        "Query": q
                    })

        # Deletion
        elif r2 > r1:

            results.append({
                "Mutation Type": "Deletion",
                "Position": f"{r1 + 1}-{r2}",
                "Reference": ref_part,
                "Query": "-"
            })

        # Insertion
        elif q2 > q1:

            results.append({
                "Mutation Type": "Insertion",
                "Position": r1 + 1,
                "Reference": "-",
                "Query": query_part
            })

    if not results:

        results.append({
            "Mutation Type": "No mutation",
            "Position": "-",
            "Reference": "-",
            "Query": "-"
        })

    return pd.DataFrame(results)


# --------------------------------------------------
# ALIGNMENT DISPLAY
# --------------------------------------------------

def get_alignment(reference, query):

    reference = clean_sequence(reference)
    query = clean_sequence(query)

    aligner = create_aligner()

    alignment = aligner.align(reference, query)[0]

    return str(alignment)
