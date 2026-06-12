# oncoPredict_TNBC: An Autonomous Agentic AI Pipeline for Biomarker Discovery and CRISPR Target Validation

An advanced, end-to-end computational biology pipeline designed to isolate oncogenic biomarkers in Triple-Negative Breast Cancer (TNBC) expression matrices, evaluate them via Machine Learning, and autonomously route findings to CRISPR-Cas9 guide design and protein biophysics validation modules.

---

## 🧬 Architectural Overview & Pipeline Workflow

This project bridges the gap between raw multi-omics transcriptomic data and clinical therapeutic target discovery through a unified 3-stage computational execution layer:

1. **Biomarker Discovery (Statistical Layer):** Executes high-throughput filtering via two-sample independent t-tests to identify statistically significant differential gene expression (filtering 'Gas Pedals' and 'Brakes' based on a critical threshold of p < 0.05).
2. **Predictive Diagnostic Modeling (Machine Learning Layer):** Trains a Random Forest Classifier acting as a consensus panel of decision trees to accurately stratify clinical patient cohorts (Healthy vs. TNBC) with high classification precision.
3. **Translational Therapeutics (CRISPR & Biophysics Layer):** Autonomously selects top-tier diagnostic biomarkers to calculate optimized gRNA knockout efficiency scores and uses BioPython protein biophysics models to analyze the structural viability (Instability Index) of the downstream protein targets.

---

## 📊 Core Pipeline Performance Indicators

### 1. High-Throughput Patient Matrix Simulation
* **Dataset Shape:** 500 Genes across 100 Virtual Patients (50 Healthy Controls / 50 TNBC Cohort)
* **Cancer Fingerprint Injection:** Algorithmic upregulation of key oncogenes ("Gas Pedals") and targeted downregulation of tumor suppressors ("Brakes") to simulate true clinical oncology phenotypes.

### 2. Machine Learning Classification Metrics
The Random Forest Classifier achieves deterministic precision on unseen cross-validated patient profiles:

| Patient Cohort | Precision | Recall | F1-Score | Support |
| :--- | :---: | :---: | :---: | :---: |
| **Healthy Controls** | 1.00 | 1.00 | 1.00 | 15 |
| **TNBC Phenotype** | 1.00 | 1.00 | 1.00 | 15 |
| **Overall Accuracy** | | | **1.00** | **30** |

### 3. Molecular Validation Outputs
* **Target Biomarker Identified:** `mRNA-001`
* **CRISPR Target Mapping:** Top candidate gRNA site identified at position 12 (PAM Site: `NGG`). Predicted Knockout Efficiency: **95.0%**.
* **Biophysical Stability Analysis:** * Molecular Weight: 2341.20 Da
  * Instability Index Score: -11.13
  * **Structural Viability Verdict:** 🟢 `HIGHLY STABLE DRUG TARGET` (Score < 40 indicates high structural feasibility for drug interaction assays).

---

## 🛠️ Technological & Software Stack
* **Programming Core:** Python
* **Data Processing & Analytics:** NumPy, Pandas, SciPy (Statistical Processing)
* **Predictive AI Engine:** Scikit-Learn (Random Forest Architecture)
* **Structural Bioinformatics Core:** BioPython (Biophysical ProtParam Analyzers)

---

## 🚀 Future Roadmap: The Agentic AI Integration
The next developmental iteration introduces an autonomous **Agentic AI Layer** leveraging Large Language Models (LLMs). This framework will allow clinical researchers to query the raw genomic data matrix using natural, conversational language. The autonomous agent will programmatically determine whether to initiate biomarker extraction, compute CRISPR designs, or execute biophysical validation scripts on-the-fly, creating a fully dynamic computational ecosystem.
