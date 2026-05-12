import pandas as pd
import matplotlib.pyplot as plt
# Load data
filepath = "data/raw/luad_mskcc_2020_clinical_data.tsv"
df = pd.read_csv(filepath, sep="\t")
# Analysis 1: Patient survival status
print("=== Survival Status ===")
print(df["Overall Survival Status"].value_counts())
# Analysis 2: Pathologic Stage distribution
print("=== Pathologic Stage ===")
print(df["Pathologic Stage"].value_counts())
# Analysis 3: Sex distribution
print("=== Sex Distribution ===")
print(df["Sex"].value_counts())
# Plot: Pathologic Stage distribution
df["Pathologic Stage"].value_counts().plot(kind="bar", color="steelblue")
plt.title("Pathologic Stage Distribution")
plt.xlabel("Stage")
plt.ylabel("Number of Patients")
plt.tight_layout()
plt.savefig("reports/stage_distribution.png")
print("Plot saved!")


