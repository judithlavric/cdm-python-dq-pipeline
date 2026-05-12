import pandas as pd
import os
# Load data
filepath = "data/raw/luad_mskcc_2020_clinical_data.tsv"
df = pd.read_csv(filepath, sep="\t")
print("Data loaded for DQ checks!")
queries = []
# Check 1: Missing values
missing = df.isnull ().sum()
missing = missing[missing > 0]
for column in missing.index:
    queries.append({
        "Check": "Missing Value",
        "Column": column,
        "Count": missing[column],
        "Severity": "High" if missing[column] > 10 else "Low"
    })
print(f"Total queries found: {len(queries)}")
for q in queries:
    print(q)

    