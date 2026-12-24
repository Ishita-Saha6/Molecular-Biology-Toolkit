# Molecular-Biology-Toolkit
A Python-based toolkit for DNA sequence analysis, PCR primer design, restriction mapping, and mutation detection.
An interactive, Python-based bioinformatics application developed to perform essential molecular biology analyses through a simple and user-friendly interface.

The Molecular Biology Toolkit brings together four useful DNA analysis tools in one platform, allowing users to explore DNA sequences, design PCR primers, study restriction enzyme digestion patterns, and identify sequence variations.

🚀 Live Application

Explore the Molecular Biology Toolkit:
"Open Molecular Biology Toolkit" (https://molecular-biology-toolkit.streamlit.app)

✨ Key Features
- Interactive dashboard providing access to four molecular biology modules.
- DNA sequence analysis with nucleotide composition and GC/AT content calculations.
- Automated PCR primer design with primer properties and product size estimation.
- Restriction enzyme analysis with recognition sites and fragment-size calculations.
- Graphical representation of linear and circular DNA restriction maps.
- DNA sequence comparison for identifying substitutions, insertions, and deletions.
- Visual representations, result tables, and individual downloadable CSV files.

🔬 Available Modules

1. DNA Sequence Analyzer
Analyzes an input DNA sequence and provides information about its nucleotide composition.

Features:
- DNA sequence validation.
- Calculation of sequence length.
- Individual nucleotide counts (A, T, G, C).
- GC and AT percentage calculations.
- Graphical representation of nucleotide composition.
- Downloadable analysis results in CSV format.

2. PCR Primer Designer
Assists in designing forward and reverse primers for a given DNA template sequence using Primer3.

Features:
- Automated forward and reverse primer design.
- Primer sequence identification.
- Primer length and GC percentage.
- Melting temperature (Tm) estimation.
- Expected PCR product size.
- Downloadable primer results in CSV format.

3. Restriction Enzyme Mapper
Analyzes restriction enzyme recognition sites and predicts DNA fragments produced by enzyme digestion.

Features:
- Identification of restriction enzyme recognition sites.
- Detection of enzyme cut positions.
- Calculation of restriction fragment sizes.
- Separate analysis of linear and circular DNA.
- Graphical linear and circular restriction maps.
- Colour-coded enzyme representation.
- Downloadable analysis results in CSV format.

4. DNA Mutation Detector
Compares two DNA sequences to identify possible differences between a reference sequence and a query sequence.

Features:
- DNA sequence validation and alignment.
- Identification of nucleotide substitutions.
- Detection of insertions and deletions.
- Mutation position identification.
- Alignment representation.
- Tabular presentation of mutation results.
- Downloadable mutation data in CSV format.

📸 Application Screenshots:

1. Main Dashboard
   <img width="1878" height="903" alt="Screenshot (982)" src="https://github.com/user-attachments/assets/4b1af348-7ee5-4c87-83d4-5c6f3277618e" />
   
2. DNA Sequence Analyzer
<img width="1888" height="880" alt="Screenshot (1001)" src="https://github.com/user-attachments/assets/b25c524d-c8b2-4ab9-b1b0-a4a9fae49a5c" />
<img width="1879" height="886" alt="Screenshot (1002)" src="https://github.com/user-attachments/assets/6941bdd0-50e9-4844-9845-17e5a61fbf47" />
<img width="1871" height="886" alt="Screenshot (1003)" src="https://github.com/user-attachments/assets/39ed3bf7-1897-42fa-a082-30eb5db12b03" />

3. PCR Primer Designer
<img width="1863" height="884" alt="Screenshot (1004)" src="https://github.com/user-attachments/assets/5f21781b-1eb3-4134-a457-15760bf35446" />
<img width="1884" height="893" alt="Screenshot (1005)" src="https://github.com/user-attachments/assets/ee829eaa-1daa-4f82-b74f-1a1c9cea0ab3" />
<img width="1878" height="886" alt="Screenshot (1006)" src="https://github.com/user-attachments/assets/a046aee4-c371-46c2-adab-74cbbc6fe0cf" />

4. Restriction Enzyme Mapper – Linear Map
<img width="1871" height="896" alt="Screenshot (1007)" src="https://github.com/user-attachments/assets/765a7e73-da72-4460-b94c-4f47a5cf7b30" />
<img width="1888" height="892" alt="Screenshot (1008)" src="https://github.com/user-attachments/assets/57e9acc5-2f34-4191-a4bf-b1b6be8c2f84" />
<img width="1874" height="899" alt="Screenshot (1009)" src="https://github.com/user-attachments/assets/558084b7-1bd3-4f33-a61d-347821241283" />

 Restriction Enzyme Mapper – Circular Map
<img width="1884" height="893" alt="Screenshot (1010)" src="https://github.com/user-attachments/assets/ab3cd247-987a-4f53-bb8d-9c99f1c13aeb" />
<img width="720" height="1135" alt="WhatsApp Image 2026-12-25 at 3 46 58 AM" src="https://github.com/user-attachments/assets/927880cc-3455-41fd-a518-1bfa424f15c8" />
<img width="1878" height="895" alt="Screenshot (1011)" src="https://github.com/user-attachments/assets/1495d72f-c1bd-4d19-8ef5-a261c128aba5" />
<img width="1878" height="899" alt="Screenshot (1012)" src="https://github.com/user-attachments/assets/4c9f5975-a71e-4636-a8f7-bfe85e0cdb49" />

5. DNA Mutation Detector
   <img width="1898" height="892" alt="Screenshot (997)" src="https://github.com/user-attachments/assets/548b2f27-2da7-411b-9406-01b777060954" />
   <img width="1890" height="892" alt="Screenshot (998)" src="https://github.com/user-attachments/assets/6ff4c4a5-7ee1-4d8f-ad84-7b0c23248b0b" />
   <img width="1892" height="886" alt="Screenshot (999)" src="https://github.com/user-attachments/assets/e065caad-f987-4a08-917c-f621d9a686d5" />
   <img width="1884" height="899" alt="Screenshot (1000)" src="https://github.com/user-attachments/assets/8b85e69d-bb9b-4f40-86f7-effa5dcf743f" />

🛠️ Technologies Used
- Python – Core programming language.   
- Streamlit – Interactive web application framework.
- Biopython – Biological sequence analysis and restriction enzyme operations.
- Primer3-py – PCR primer design.
- Pandas – Data handling and tabular results.
- Matplotlib – Graphical visualization.
- NumPy – Numerical operations.

📂 Project Structure

Molecular-Biology-Toolkit/
│
├── app.py
├── dna_analysis.py
├── primer_design.py
├── restriction_mapping.py
├── mutation_detection.py
├── requirements.txt
│
└── README.md

⚙️ Installation and Usage
To run the application locally:

1. Clone the repository
git clone

2. Navigate to the project folder
cd Molecular-Biology-Toolkit

3. Install the required dependencies
python -m pip install -r requirements.txt

4. Launch the application
streamlit run app.py

5. Open the local URL displayed in the terminal to access the application.

🧪 Analysis Overview

The toolkit uses different computational approaches for its four modules:
- Sequence Analysis: Evaluates nucleotide composition and calculates GC and AT percentages.
- Primer Design: Uses Primer3 to identify suitable forward and reverse primer candidates.
- Restriction Mapping: Identifies restriction enzyme recognition sites and predicts fragment sizes for linear and circular DNA.
- Mutation Detection: Uses sequence alignment to compare DNA sequences and identify substitutions, insertions, and deletions.

📥 Downloadable Results

The application provides individual downloadable CSV files containing the analysis results from its four modules:
- DNA Sequence Analyzer: Nucleotide counts, sequence length, and GC/AT percentages.
- PCR Primer Designer: Forward and reverse primer details, including their properties and expected product size.
- Restriction Enzyme Mapper: Restriction sites, cut positions, and fragment-size information.
- DNA Mutation Detector: Identified substitutions, insertions, deletions, and their positions.

These downloadable files allow users to save and review their analysis results for further study.

👩‍💻 Author

Ishita Saha

B.Tech. Biotechnology (3rd Year)

Adamas University (Batch: 2024-2028)
