# Clinical Trial Data Quality Pipeline — Oncology (NSCLC)

## Project Overview
End-to-end clinical data management pipeline built on real-world oncology data.
Dataset: Lung Adenocarcinoma (MSK, J Thorac Oncol 2020) — 604 patients

## Skills Demonstrated
- Clinical Data Management (CDM)
- Data Quality Checks (DQC)
- CDISC-aligned data handling
- Python (Pandas, Matplotlib)
- Automated Excel reporting

## Scripts
- 01_data_load.py — Load and inspect clinical dataset
- 02_dq_checks.py — Automated data quality checks
- 03_analysis.py — Clinical analysis and visualization
- 04_export_report.py — Export DQ report to Excel

## Key Findings
- 604 patients, 29 clinical variables
- 8 data quality issues identified
- Highest missing data: Standardized uptake values (67 missing)
- Stage distribution: Stage 1 (74%), Stage 2 (16%), Stage 3 (10%)

## Data Source
cBioPortal — Lung Adenocarcinoma (MSK, J Thorac Oncol 2020)
https://www.cbioportal.org
data/raw/
raw/
reports/dq_report.xlsx
.DS_Store

