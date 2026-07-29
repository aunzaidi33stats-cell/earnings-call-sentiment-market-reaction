# descriptive_statistics.py

import pandas as pd

# ===========================
# Load Dataset
# ===========================

file_path = "master_dataset.xlsx"
df = pd.read_excel(file_path)

# ===========================
# Variables Used in the Study
# ===========================

variables = [
    "Net_Sentiment",
    "Tone_Score",
    "Sentiment_Score",
    "Abnormal_1D",
    "Abnormal_3D",
    "Abnormal_5D"
]

data = df[variables]

# ===========================
# Calculate Descriptive Statistics
# ===========================

desc = pd.DataFrame(index=variables)

desc["Count"] = data.count()
desc["Mean"] = data.mean()
desc["Median"] = data.median()
desc["Std. Dev"] = data.std()
desc["Minimum"] = data.min()
desc["Maximum"] = data.max()
desc["Skewness"] = data.skew()
desc["Kurtosis"] = data.kurt()

desc = desc.round(4)

# ===========================
# Display Results
# ===========================

print("\nDESCRIPTIVE STATISTICS\n")
print(desc)

# ===========================
# Export to Excel
# ===========================

output_file = "descriptive_statistics.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    desc.to_excel(writer, sheet_name="Descriptive Statistics")

print(f"\nResults saved to '{output_file}'")