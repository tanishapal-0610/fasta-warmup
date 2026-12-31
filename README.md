FASTA Sequence Property Analyzer (Level 1 Warm-Up)
Overview

A lightweight Python script that reads any standard FASTA sequence file and reports basic sequence properties—total length, GC content percentage, and individual nucleotide composition (A, T, G, C)—into a structured CSV report.

Public Dataset Used

• Source: NCBI Nucleotide Database
• Sequence: Severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2) isolate Wuhan-Hu-1, complete genome (NC_045512.2)
• Input File: sequence.fasta
• Generated Report: output.csv

How to Run
Run the script from the terminal by passing the input FASTA file and desired output CSV file name as arguments:
bash
python script.py sequence.fasta output.csv


Key Decisions Made

1. Standard Library Only: Used Python's built-in sys and csv modules instead of external bioinformatics packages so the script runs immediately in any Python environment without extra installations.
2. Command-Line Arguments (sys.argv): Avoided hardcoding file names so the script works on any FASTA file (single or multi-sequence) of the same format.
3. Case Normalization: Converted all sequence lines to uppercase (.upper()) during parsing so mixed-case or lowercase characters in any FASTA file are counted accurately.
4. Clean Header Extraction: Extracted only the primary accession ID (before the first space on > lines) to keep the CSV output table clean and easy to read.
