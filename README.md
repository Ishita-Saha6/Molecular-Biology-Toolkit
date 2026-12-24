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
<img width="1890" height="901" alt="Screenshot (983)" src="https://github.com/user-attachments/assets/9bdd9ee7-d773-40c1-8c08-7ca7a95a9223" />
<img width="1886" height="884" alt="Screenshot (984)" src="https://github.com/user-attachments/assets/d027817c-2780-4769-ac4c-21e903191852" />
<img width="1890" height="899" alt="Screenshot (985)" src="https://github.com/user-attachments/assets/0e9f0c51-aa34-43df-828a-92a2f51ba546" />
<img width="1894" height="899" alt="Screenshot (986)" src="https://github.com/user-attachments/assets/4750c403-9f84-4e6e-8e2d-c8a356981ddd" />

3. PCR Primer Designer
<img width="1890" height="895" alt="Screenshot (987)" src="https://github.com/user-attachments/assets/4a68aa8f-4264-49e0-92d3-4773d8a6d8f8" />
<img width="1894" height="897" alt="Screenshot (988)" src="https://github.com/user-attachments/assets/9feec102-d0aa-4d50-a9e5-4dcd1b437805" />
<img width="1882" height="888" alt="Screenshot (989)" src="https://github.com/user-attachments/assets/312a1646-7ff6-4515-b569-efe7509c57b6" />

4. Restriction Enzyme Mapper – Linear Map
<img width="1886" height="892" alt="Screenshot (990)" src="https://github.com/user-attachments/assets/3ab52d94-3a44-446b-9fe8-32f4150561b3" />
<img width="1896" height="903" alt="Screenshot (991)" src="https://github.com/user-attachments/assets/2274ef03-f672-45a6-a80a-2f111ab7fdb6" />
<img width="1894" height="890" alt="Screenshot (992)" src="https://github.com/user-attachments/assets/b84cd350-6207-4449-a58f-9a478415a9f7" />
<img width="1878" height="891" alt="Screenshot (993)" src="https://github.com/user-attachments/assets/5fe17c51-eaae-4f48-affe-85f84d1eb90d" />

 Restriction Enzyme Mapper – Circular Map
 <img width="1884" height="891" alt="Screenshot (994)" src="https://github.com/user-attachments/assets/22aca118-d5b1-433d-b12e-f1581ee0ac65" />
 <img width="720" height="827" alt="WhatsApp Image 2026-12-25 at 2 13 50 AM" src="https://github.com/user-attachments/assets/b6d7a711-78da-489e-9c63-0256d4e2d165" />
 <img width="1888" height="884" alt="Screenshot (995)" src="https://github.com/user-attachments/assets/e028bfb5-19c3-44ad-88c8-937e02ca584f" />
 <img width="1890" height="892" alt="Screenshot (996)" src="https://github.com/user-attachments/assets/ddf75aed-39ac-4abf-92a1-46c4d693551b" />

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
git clone https://github.com/YOUR-USERNAME/Molecular-Biology-Toolkit.git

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
