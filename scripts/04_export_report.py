import pandas as pd
import openpyxl
# Load data
filepath = "data/raw/luad_mskcc_2020_clinical_data.tsv"
df = pd.read_csv(filepath, sep="\t")
# Build query list
queries = []
# Check 1: Missing values
missing = df.isnull().sum()
missing = missing[missing > 0]
for column in missing.index:
    queries.append({
        "Check": "Missing Value",
        "Column": column,
        "Count": int(missing[column]),
        "Severity": "High" if missing[column] > 10 else "Low"
    })
    # Convert to DataFrame
df_queries = pd.DataFrame(queries)
# Export to Excel
df_queries.to_excel("reports/dq_report.xlsx", index=False)
print("Report exported to reports/dq_report.xlsx")
