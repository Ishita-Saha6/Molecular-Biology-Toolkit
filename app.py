
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from dna_analysis import analyse_dna
from primer_design import design_primers
from restriction_mapping import (
    analyse_restriction,
    analyse_circular_restriction,
    create_linear_map,
    create_circular_map
)
from mutation_detection import detect_mutations, get_alignment


# Page settings
st.set_page_config(
    page_title="Molecular Biology Toolkit",
    page_icon="🧬",
    layout="wide"
)

st.title("🧬 Molecular Biology Toolkit")
st.write(
    "A collection of tools for DNA sequence analysis, "
    "PCR primer design, restriction mapping and mutation detection."
)

st.sidebar.title("Select a Tool")

tool = st.sidebar.radio(
    "Choose a module:",
    [
        "DNA Sequence Analyzer",
        "PCR Primer Designer",
        "Restriction Enzyme Mapper",
        "DNA Mutation Detector"
    ]
)


# 1. DNA SEQUENCE ANALYZER
if tool == "DNA Sequence Analyzer":

    st.header("DNA Sequence Analyzer")

    sequence = st.text_area(
        "Enter your DNA sequence:",
        placeholder="Enter A, T, G and C..."
    )

    if st.button("Analyze DNA"):
        try:
            result = analyse_dna(sequence)

            st.subheader("Analysis Results")
            st.write(result)

            counts = {
                base: result[base]
                for base in ["A", "T", "G", "C"]
            }

            fig, ax = plt.subplots()
            ax.bar(counts.keys(), counts.values())
            ax.set_xlabel("Nucleotide")
            ax.set_ylabel("Count")
            ax.set_title("Nucleotide Composition")

            st.pyplot(fig)
            plt.close(fig)

            csv_data = pd.DataFrame(
                list(result.items()),
                columns=["Parameter", "Value"]
            ).to_csv(index=False)

            st.download_button(
                "Download Results (CSV)",
                csv_data,
                "DNA_Analysis_Results.csv",
                "text/csv"
            )

        except Exception as e:
            st.error(str(e))


# 2. PCR PRIMER DESIGNER
elif tool == "PCR Primer Designer":

    st.header("PCR Primer Designer")

    sequence = st.text_area(
        "Enter your DNA template sequence:",
        placeholder="Enter a DNA sequence of at least 100 bases..."
    )

    if st.button("Design Primers"):
        try:
            result = design_primers(sequence)

            if not result or "PRIMER_LEFT_0_SEQUENCE" not in result:
                st.warning("No suitable primers were found.")
            else:
                primer_data = {
                    "Parameter": [
                        "Forward Primer",
                        "Reverse Primer",
                        "Forward Length",
                        "Reverse Length",
                        "Forward GC %",
                        "Reverse GC %",
                        "Forward Tm (°C)",
                        "Reverse Tm (°C)",
                        "Product Size (bp)"
                    ],
                    "Value": [
                        result["PRIMER_LEFT_0_SEQUENCE"],
                        result["PRIMER_RIGHT_0_SEQUENCE"],
                        result["PRIMER_LEFT_0"][1],
                        result["PRIMER_RIGHT_0"][1],
                        result["PRIMER_LEFT_0_GC_PERCENT"],
                        result["PRIMER_RIGHT_0_GC_PERCENT"],
                        result["PRIMER_LEFT_0_TM"],
                        result["PRIMER_RIGHT_0_TM"],
                        result["PRIMER_PAIR_0_PRODUCT_SIZE"]
                    ]
                }

                table = pd.DataFrame(primer_data)

                st.subheader("Primer Design Results")
                st.dataframe(table, use_container_width=True)

                st.download_button(
                    "Download Results (Excel)",
                    table.to_csv(index=False),
                    "PCR_Primer_Results.csv",
                    "text/csv"
                )

                st.info(
                    "Primer results are computational predictions. "
                    "Experimental validation is required."
                )

        except Exception as e:
            st.error(str(e))


# 3. RESTRICTION ENZYME MAPPER
elif tool == "Restriction Enzyme Mapper":

    st.header("Restriction Enzyme Mapper")

    sequence = st.text_area(
        "Enter your DNA sequence:",
        placeholder="Enter a DNA sequence..."
    )

    dna_type = st.radio(
        "Select DNA structure:",
        ["Linear DNA", "Circular DNA"]
    )

    if st.button("Map Restriction Sites"):
        try:
            if dna_type == "Linear DNA":

                sites, fragments = analyse_restriction(sequence)

                st.subheader("Restriction Sites")
                st.dataframe(sites, use_container_width=True)

                st.subheader("Fragment Sizes")
                st.dataframe(fragments, use_container_width=True)

                fig = create_linear_map(sequence, sites)

            else:

                sites, fragments = analyse_circular_restriction(sequence)

                st.subheader("Restriction Sites")
                st.dataframe(sites, use_container_width=True)

                st.subheader("Combined Digest Fragment Sizes")
                st.dataframe(fragments, use_container_width=True)

                fig = create_circular_map(sequence, sites)

            st.subheader("Restriction Map")
            st.pyplot(fig)
            plt.close(fig)

            st.download_button(
                "Download Restriction Sites (CSV)",
                sites.to_csv(index=False),
                "Restriction_Sites.csv",
                "text/csv"
            )

            st.download_button(
                "Download Fragment Sizes (CSV)",
                fragments.to_csv(index=False),
                "Restriction_Fragments.csv",
                "text/csv"
            )

        except Exception as e:
            st.error(str(e))


# 4. DNA MUTATION DETECTOR
elif tool == "DNA Mutation Detector":

    st.header("DNA Mutation Detector")

    reference = st.text_area(
        "Enter Reference DNA Sequence:",
        placeholder="Enter the original DNA sequence..."
    )

    query = st.text_area(
        "Enter Query DNA Sequence:",
        placeholder="Enter the sequence to compare..."
    )

    if st.button("Detect Mutations"):
        try:
            results = detect_mutations(reference, query)

            st.subheader("Mutation Results")
            st.dataframe(results, use_container_width=True)

            st.subheader("Sequence Alignment")
            alignment = get_alignment(reference, query)

            st.code(alignment)

            st.download_button(
                "Download Mutation Results (CSV)",
                results.to_csv(index=False),
                "DNA_Mutation_Results.csv",
                "text/csv"
            )

        except Exception as e:
            st.error(str(e))


st.sidebar.markdown("---")
st.sidebar.caption("Molecular Biology Toolkit")
