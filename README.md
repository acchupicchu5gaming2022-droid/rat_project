# Urban Rat Population Genomics Pipeline 🐀🧬

An automated bioinformatics pipeline designed to analyze mitochondrial genome evolution in urban brown rats (*Rattus norvegicus*) against ancestral baselines.

## 📊 Project Overview
This project investigates the metabolic and structural genetic drift of *Rattus norvegicus* following global urban colonization. The pipeline isolates the mitochondrial Cytochrome b (*cytb*) gene from high-resolution urban genomes and evaluates sequence identity against wild-type ancestral strains.

### 🗂️ Dataset Composition (n = 12)
* **Urban Population:** 6 full-length mitochondrial genomes from Manhattan, NY (Isolates: 37, 41, 56, 57, 62, 86).
* **Ancestral Population:** 6 wild-type *Rattus norvegicus* fragments from Hanoi, Vietnam (`Haha` series).

---

## 🔬 Core Findings
1. **Targeted Gene Conservation:** Pairwise alignment calculations revealed a definitive **100.00% average sequence identity** across the 629-bp Cytochrome b locus, indicating extreme purifying selection on core metabolic pathways.
2. **Structural Macro-Divergence:** While the functional *cytb* window remains identical, the wider mitochondrial genomes display clear length polymorphisms, distinctively splitting into **Uptown variants (16,311 bp)** and **Downtown variants (16,307 bp)** due to neutral genetic drift in non-coding regions.

---

## 🛠️ Pipeline Architecture
* `extract_cytb.py`: Automatically parses multi-record FASTA files, handles sequential indexing, and slices out exact *cytb* target coordinates.
* `filter_asia_rats.py`: A data-cleaning utility that filters out environmental and laboratory noise to isolate pure ancestral sequences.
* `analyze_rats.py`: Computes a comprehensive cross-population local alignment matrix optimized to handle varying fragment lengths without artificial gap penalties.

---

## 💻 Technical Environment
* **OS:** Pop!_OS / Linux
* **Language:** Python 3
* **Primary Libraries:** Biopython (`Bio.SeqIO`, `Bio.Align.PairwiseAligner`)
