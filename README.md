# Kinome-wide Structural Comparison using TM-align

## Overview
This repository contains scripts developed for a kinome-wide
structural comparison between AlphaFold-predicted human kinase
structures and experimentally resolved PDB structures. The goal
is to quantify structural similarity and identify global versus
domain-level agreement relevant to kinase regulation mechanisms.

## Project Background
Protein kinases play a central role in cellular signaling and are
often regulated by phosphorylation-dependent conformational
changes. With the availability of high-confidence AlphaFold
models and numerous experimental kinase structures, it is now
possible to systematically compare predicted and experimental
structures at scale.

## Input Data
- AlphaFold-predicted human kinase structures (PDB format)
- Experimentally resolved kinase structures from the Protein
  Data Bank (PDB)

> Note: Large structure files are not included in this repository.

## Tools and Technologies
- TM-align (protein structure alignment)
- Bash (pipeline automation)
- Python 3 (parsing and data extraction)
- Linux environment

## Pipeline Summary
1. Collect AlphaFold and experimental kinase structures
2. Match structures using UniProt IDs
3. Perform structural alignment using TM-align
4. Extract alignment statistics (TM-score, RMSD, aligned length)
5. Export results into CSV format for downstream analysis

## Scripts
- `run_tmalign_main.sh`  
  Runs batch TM-align between experimental and AlphaFold structures

- `parse_tmalign_results.py`  
  Extracts alignment statistics from TM-align output files

- `export_for_excel.py`  
  Converts parsed results into Excel-compatible CSV format

- `filter_tmalign_results.py`  
  Filters alignments based on quality thresholds

## Output
- CSV files containing alignment metrics
- Data suitable for statistical analysis and visualization

## Author
Suhas  
MSc Bioinformatics / Computational Biology

## Status
Ongoing research project
