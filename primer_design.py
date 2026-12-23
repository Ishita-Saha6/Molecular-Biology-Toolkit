
import primer3

def design_primers(sequence):

    sequence = sequence.upper().replace(" ", "").replace("\n", "")

    if not sequence:
        raise ValueError("Please enter a DNA sequence.")

    if any(base not in "ATGC" for base in sequence):
        raise ValueError("Only A, T, G and C are allowed.")

    if len(sequence) < 100:
        raise ValueError("DNA sequence must be at least 100 bases long.")

    result = primer3.bindings.design_primers(
        {
            "SEQUENCE_ID": "DNA_Sequence",
            "SEQUENCE_TEMPLATE": sequence
        },
        {
            "PRIMER_OPT_SIZE": 20,
            "PRIMER_MIN_SIZE": 18,
            "PRIMER_MAX_SIZE": 24,
            "PRIMER_OPT_TM": 60.0,
            "PRIMER_MIN_TM": 57.0,
            "PRIMER_MAX_TM": 63.0,
            "PRIMER_MIN_GC": 40.0,
            "PRIMER_MAX_GC": 60.0,
            "PRIMER_NUM_RETURN": 5,
            "PRIMER_PRODUCT_SIZE_RANGE": [[100, 500]]
        }
    )

    return result
