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

# MAIN HEADER
st.markdown(
    """
    <div style="
        background-color:#0B1F33;
        padding:30px;
        border-radius:14px;
        margin-bottom:25px;
    ">
        <h1 style="color:white; margin-bottom:8px;">
            🧬 Molecular Biology Toolkit
        </h1>
        <p style="color:#B9D4E5; font-size:16px; margin:0;">
            A scientific workspace for DNA analysis,
            PCR primer design, restriction mapping
            and mutation detection.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

def set_tool(tool_name):
    st.session_state["tool"] = tool_name

# SIDEBAR NAVIGATION
st.sidebar.title("Molecular Biology Toolkit")

tool = st.sidebar.radio(
    "Navigate to:",
    [
        "Dashboard",
        "DNA Sequence Analyzer",
        "PCR Primer Designer",
        "Restriction Enzyme Mapper",
        "DNA Mutation Detector"
    ],
    key="tool"
)

# MAIN DASHBOARD
if tool == "Dashboard":

    st.subheader("Welcome to Your Workspace")

    st.write(
        "Select a molecular biology tool below to get started."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.markdown("### 🧬 DNA Sequence Analyzer")

            st.write(
                "Analyze DNA sequences, calculate nucleotide "
                "composition and determine GC and AT content."
            )

            st.button(
    "Open DNA Analyzer",
    key="open_dna",
    use_container_width=True,
    on_click=set_tool,
    args=("DNA Sequence Analyzer",)
            )

        with st.container(border=True):

            st.markdown("### 🧪 PCR Primer Designer")

            st.write(
                "Design forward and reverse primers and "
                "evaluate their sequence properties."
            )

            st.button(
    "Open Primer Designer",
    key="open_primer",
    use_container_width=True,
    on_click=set_tool,
    args=("PCR Primer Designer",)
)

    with col2:

        with st.container(border=True):

            st.markdown("### ✂️ Restriction Enzyme Mapper")

            st.write(
                "Identify restriction sites and visualize "
                "linear and circular DNA restriction maps."
            )

            st.button(
    "Open Restriction Mapper",
    key="open_restriction",
    use_container_width=True,
    on_click=set_tool,
    args=("Restriction Enzyme Mapper",)
)  

        with st.container(border=True):

            st.markdown("### 🔬 DNA Mutation Detector")

            st.write(
                "Compare DNA sequences and identify "
                "substitutions, insertions and deletions."
            )

            st.button(
    "Open Mutation Detector",
    key="open_mutation",
    use_container_width=True,
    on_click=set_tool,
    args=("DNA Mutation Detector",)
)

    st.divider()

    st.caption(
        "Molecular Biology Toolkit | DNA Analysis and Research Tools"
    )

# 1. DNA SEQUENCE ANALYZER
if tool == "DNA Sequence Analyzer":

    st.header("DNA Sequence Analyzer")
    st.caption("Analyze nucleotide composition and sequence properties.")

    sequence = st.text_area(
        "Enter your DNA sequence:",
        placeholder="Enter A, T, G and C...",
        height=150
    )

    if st.button("Analyze DNA", type="primary"):

        try:
            result = analyse_dna(sequence)

            st.subheader("Sequence Overview")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Sequence Length",
                f'{result["Length"]:,} bp'
            )

            col2.metric(
                "GC Content",
                f'{result["GC Percentage"]}%'
            )

            col3.metric(
                "AT Content",
                f'{result["AT Percentage"]}%'
            )

            st.divider()

            st.subheader("Nucleotide Composition")

            counts = {
                base: result[base]
                for base in ["A", "T", "G", "C"]
            }

            nucleotide_colors = {
                "A": "#20C9B0",
                "T": "#5795F5",
                "G": "#A77BEB",
                "C": "#F0A444"
            }

            fig, ax = plt.subplots(figsize=(10, 5))

            fig.patch.set_facecolor("#F2F6FA")
            ax.set_facecolor("#F2F6FA")

            bars = ax.bar(
                counts.keys(),
                counts.values(),
                color=[
                    nucleotide_colors[base]
                    for base in counts.keys()
                ],
                width=0.55,
                edgecolor="white",
                linewidth=1.5
            )

            ax.bar_label(
                bars,
                padding=5,
                fontsize=11,
                fontweight="bold",
                color="#0B1F33"
            )

            ax.set_xlabel(
                "Nucleotide",
                fontsize=11,
                color="#0B1F33",
                labelpad=10
            )

            ax.set_ylabel(
                "Number of Bases",
                fontsize=11,
                color="#0B1F33",
                labelpad=10
            )

            ax.set_title(
                "DNA Nucleotide Composition",
                fontsize=15,
                fontweight="bold",
                color="#0B1F33",
                pad=18
            )

            ax.grid(
                axis="y",
                linestyle="--",
                alpha=0.25
            )

            ax.set_axisbelow(True)
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            ax.spines["left"].set_color("#C7D3DF")
            ax.spines["bottom"].set_color("#C7D3DF")

            ax.tick_params(colors="#0B1F33")

            ax.set_ylim(
                0,
                max(counts.values()) * 1.18
                if max(counts.values()) > 0 else 1
            )

            fig.tight_layout()

            st.pyplot(fig, use_container_width=True)
            plt.close(fig)

            st.subheader("Detailed Results")

            result_table = pd.DataFrame(
                list(result.items()),
                columns=["Parameter", "Value"]
            )

            st.dataframe(
                result_table,
                use_container_width=True,
                hide_index=True
            )

            csv_data = result_table.to_csv(index=False)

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
    st.caption(
        "Design and evaluate forward and reverse primers "
        "for PCR amplification."
    )

    sequence = st.text_area(
        "Enter your DNA template sequence:",
        placeholder="Paste your DNA sequence here (A, T, G, C)...",
        height=160
    )

    if st.button("Design Primers", type="primary"):

        try:
            with st.spinner("Designing suitable primers..."):

                result = design_primers(sequence)

            if not result or "PRIMER_LEFT_0_SEQUENCE" not in result:
                st.warning(
                    "No suitable primers were found. "
                    "Try another DNA sequence."
                )

            else:

                st.success("Primer design completed successfully!")

                st.divider()

                st.subheader("Primer Design Results")

                # PRODUCT SIZE
                product_size = result["PRIMER_PAIR_0_PRODUCT_SIZE"]

                st.markdown(
                    """
                    <div style="
                        background-color:#E6F4F5;
                        padding:18px;
                        border-radius:12px;
                        text-align:center;
                        border:1px solid #B7DFDF;
                    ">
                        <p style="
                            color:#245B65;
                            font-size:14px;
                            margin-bottom:5px;
                        ">EXPECTED PCR PRODUCT SIZE</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.metric(
                    "Product Size",
                    f"{product_size} bp"
                )

                st.divider()

                # FORWARD AND REVERSE PRIMER CARDS
                forward_col, reverse_col = st.columns(2)

                with forward_col:

                    with st.container(border=True):

                        st.markdown("### Forward Primer")

                        st.code(
                            result["PRIMER_LEFT_0_SEQUENCE"],
                            language=None
                        )

                        st.metric(
                            "Primer Length",
                            f'{result["PRIMER_LEFT_0"][1]} bp'
                        )

                        st.metric(
                            "GC Content",
                            f'{result["PRIMER_LEFT_0_GC_PERCENT"]:.2f}%'
                        )

                        st.metric(
                            "Melting Temperature",
                            f'{result["PRIMER_LEFT_0_TM"]:.2f} °C'
                        )

                with reverse_col:

                    with st.container(border=True):

                        st.markdown("### Reverse Primer")

                        st.code(
                            result["PRIMER_RIGHT_0_SEQUENCE"],
                            language=None
                        )

                        st.metric(
                            "Primer Length",
                            f'{result["PRIMER_RIGHT_0"][1]} bp'
                        )

                        st.metric(
                            "GC Content",
                            f'{result["PRIMER_RIGHT_0_GC_PERCENT"]:.2f}%'
                        )

                        st.metric(
                            "Melting Temperature",
                            f'{result["PRIMER_RIGHT_0_TM"]:.2f} °C'
                        )

                st.divider()

                # DETAILED RESULTS TABLE
                st.subheader("Detailed Primer Information")

                primer_data = {
                    "Parameter": [
                        "Forward Primer",
                        "Reverse Primer",
                        "Forward Primer Length",
                        "Reverse Primer Length",
                        "Forward GC Content",
                        "Reverse GC Content",
                        "Forward Melting Temperature",
                        "Reverse Melting Temperature",
                        "Expected Product Size"
                    ],

                    "Value": [
                        result["PRIMER_LEFT_0_SEQUENCE"],
                        result["PRIMER_RIGHT_0_SEQUENCE"],
                        f'{result["PRIMER_LEFT_0"][1]} bp',
                        f'{result["PRIMER_RIGHT_0"][1]} bp',
                        f'{result["PRIMER_LEFT_0_GC_PERCENT"]:.2f}%',
                        f'{result["PRIMER_RIGHT_0_GC_PERCENT"]:.2f}%',
                        f'{result["PRIMER_LEFT_0_TM"]:.2f} °C',
                        f'{result["PRIMER_RIGHT_0_TM"]:.2f} °C',
                        f'{product_size} bp'
                    ]
                }

                table = pd.DataFrame(primer_data)

                st.dataframe(
                    table,
                    use_container_width=True,
                    hide_index=True
                )

                # DOWNLOAD
                st.download_button(
                    "Download Primer Results (CSV)",
                    table.to_csv(index=False),
                    "PCR_Primer_Results.csv",
                    "text/csv"
                )

                st.info(
                    "Note: Primer results are computational predictions. "
                    "Experimental validation is required before practical use."
                )

        except Exception as e:
            st.error(str(e))

# 3. RESTRICTION ENZYME MAPPER
elif tool == "Restriction Enzyme Mapper":

    st.header("Restriction Enzyme Mapper")
    st.caption(
        "Identify restriction enzyme recognition sites, "
        "analyse DNA fragments and visualize restriction maps."
    )

    # DNA SEQUENCE INPUT
    sequence = st.text_area(
        "Enter your DNA sequence:",
        placeholder="Enter your DNA sequence using A, T, G and C...",
        height=150
    )

    # DNA STRUCTURE SELECTION
    st.subheader("DNA Structure")

    dna_structure = st.radio(
        "Select the DNA structure:",
        ["Linear DNA", "Circular DNA"],
        horizontal=True
    )

    if st.button("Analyse Restriction Sites", type="primary"):

        try:

            with st.spinner("Analysing restriction sites..."):

                if dna_structure == "Linear DNA":

                    site_table, fragment_table = analyse_restriction(
                        sequence
                    )

                    fig = create_linear_map(
                        sequence,
                        site_table
                    )

                else:

                    site_table, fragment_table = analyse_circular_restriction(
                        sequence
                    )

                    fig = create_circular_map(
                        sequence,
                        site_table
                    )

            st.success("Restriction analysis completed!")

            st.divider()

            # SEQUENCE OVERVIEW
            st.subheader("Sequence Overview")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "DNA Length",
                f"{len(''.join(sequence.split()))} bp"
            )

            col2.metric(
                "DNA Structure",
                dna_structure
            )

            col3.metric(
                "Restriction Sites",
                len(site_table)
            )

            st.divider()

            # RESTRICTION MAP
            st.subheader("Restriction Map")

            st.pyplot(
                fig,
                use_container_width=True
            )

            plt.close(fig)

            st.divider()

            # RESTRICTION SITE DETAILS
            st.subheader("Restriction Site Information")

            st.dataframe(
                site_table,
                use_container_width=True,
                hide_index=True
            )

            # FRAGMENT INFORMATION
            st.subheader("DNA Fragment Information")

            st.dataframe(
                fragment_table,
                use_container_width=True,
                hide_index=True
            )

            # DOWNLOAD RESULTS
            st.divider()

            col1, col2 = st.columns(2)

            with col1:

                st.download_button(
                    "Download Restriction Sites (CSV)",
                    site_table.to_csv(index=False),
                    "Restriction_Sites.csv",
                    "text/csv"
                )

            with col2:

                st.download_button(
                    "Download Fragment Sizes (CSV)",
                    fragment_table.to_csv(index=False),
                    "DNA_Fragment_Sizes.csv",
                    "text/csv"
                )

        except Exception as e:

            st.error(str(e))

# 4. DNA MUTATION DETECTOR
elif tool == "DNA Mutation Detector":

    st.header("DNA Mutation Detector")
    st.caption(
        "Compare two DNA sequences to identify substitutions, "
        "insertions and deletions."
    )

    # DNA SEQUENCE INPUT
    ref_col, query_col = st.columns(2)

    with ref_col:
        st.markdown("### Reference Sequence")

        reference = st.text_area(
            "Enter reference DNA:",
            placeholder="Enter A, T, G and C...",
            height=180,
            key="reference_sequence"
        )

    with query_col:
        st.markdown("### Query Sequence")

        query = st.text_area(
            "Enter query DNA:",
            placeholder="Enter A, T, G and C...",
            height=180,
            key="query_sequence"
        )

    if st.button("Detect Mutations", type="primary"):

        try:

            with st.spinner("Comparing DNA sequences..."):

                # NORMALIZE SEQUENCES
                clean_reference = "".join(
                    reference.upper().split()
                )

                clean_query = "".join(
                    query.upper().split()
                )

                # DETECT MUTATIONS
                mutation_table = detect_mutations(
                    clean_reference,
                    clean_query
                )

                # GENERATE ALIGNMENT
                alignment = get_alignment(
                    clean_reference,
                    clean_query
                )

            st.divider()

            # MUTATION SUMMARY
            st.subheader("Mutation Summary")

            if mutation_table.iloc[0]["Mutation Type"] == "No mutation":

                st.success(
                    "No mutations detected! "
                    "The two DNA sequences are identical."
                )

                st.metric("Total Mutations", 0)

            else:

                total_mutations = len(mutation_table)

                substitutions = (
                    mutation_table["Mutation Type"] == "Substitution"
                ).sum()

                insertions = (
                    mutation_table["Mutation Type"] == "Insertion"
                ).sum()

                deletions = (
                    mutation_table["Mutation Type"] == "Deletion"
                ).sum()

                col1, col2, col3, col4 = st.columns(4)

                col1.metric(
                    "Total Mutations",
                    total_mutations
                )

                col2.metric(
                    "Substitutions",
                    substitutions
                )

                col3.metric(
                    "Insertions",
                    insertions
                )

                col4.metric(
                    "Deletions",
                    deletions
                )

                st.divider()

                # COLOUR-CODED MUTATION RESULTS
                st.subheader("Mutation Results")

                def highlight_mutations(row):

                    if row["Mutation Type"] == "Substitution":
                        return [
                            "background-color: #FFF1D6"
                        ] * len(row)

                    elif row["Mutation Type"] == "Insertion":
                        return [
                            "background-color: #DDF5E8"
                        ] * len(row)

                    elif row["Mutation Type"] == "Deletion":
                        return [
                            "background-color: #FCE1E5"
                        ] * len(row)

                    return [""] * len(row)

                styled_table = mutation_table.style.apply(
                    highlight_mutations,
                    axis=1
                )

                st.dataframe(
                    styled_table,
                    use_container_width=True,
                    hide_index=True
                )

                # COLOUR LEGEND
                st.markdown(
                    """
                    **Colour Legend**

                    🟡 Substitution &nbsp;&nbsp;
                    🟢 Insertion &nbsp;&nbsp;
                    🔴 Deletion
                    """
                )

            st.divider()

            # SEQUENCE ALIGNMENT
            st.subheader("Sequence Alignment")

            st.caption(
                "Alignment of the reference and query DNA sequences."
            )

            st.code(
                alignment,
                language=None
            )

            # DOWNLOAD RESULTS
            st.divider()

            st.subheader("Download Results")

            st.download_button(
                "Download Mutation Results (CSV)",
                mutation_table.to_csv(index=False),
                "DNA_Mutation_Results.csv",
                "text/csv"
            )

        except Exception as e:

            st.error(str(e))

st.sidebar.markdown("---")
st.sidebar.caption("Molecular Biology Toolkit")

