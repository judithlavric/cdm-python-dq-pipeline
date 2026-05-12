import pandas as pd
import os
# Define file path
filepath = "data/raw/luad_mskcc_2020_clinical_data.tsv" 
df = pd.read_csv(filepath, sep="\t")
print("Data loaded successfully!")
# Show basic information
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
