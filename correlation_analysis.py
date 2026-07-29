# correlation_analysis.py

import pandas as pd
import numpy as np
from scipy.stats import pearsonr, spearmanr
import matplotlib.pyplot as plt

# ===========================
# Load Dataset
# ===========================

file_path = "master_dataset.xlsx"
df = pd.read_excel(file_path)

# ===========================
# Variables Used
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
# Pearson Correlation
# ===========================

pearson_corr = data.corr(method="pearson")

pearson_p = pd.DataFrame(
    np.ones((len(variables), len(variables))),
    index=variables,
    columns=variables
)

for i in variables:
    for j in variables:
        temp = data[[i, j]].dropna()
        if i != j:
            _, p = pearsonr(temp[i], temp[j])
            pearson_p.loc[i, j] = p

# ===========================
# Spearman Correlation
# ===========================

spearman_corr = data.corr(method="spearman")

spearman_p = pd.DataFrame(
    np.ones((len(variables), len(variables))),
    index=variables,
    columns=variables
)

for i in variables:
    for j in variables:
        temp = data[[i, j]].dropna()
        if i != j:
            _, p = spearmanr(temp[i], temp[j])
            spearman_p.loc[i, j] = p

# ===========================
# Display Results
# ===========================

print("\nPEARSON CORRELATION\n")
print(pearson_corr.round(4))

print("\nPEARSON P-VALUES\n")
print(pearson_p.round(4))

print("\nSPEARMAN CORRELATION\n")
print(spearman_corr.round(4))

print("\nSPEARMAN P-VALUES\n")
print(spearman_p.round(4))

# ===========================
# Save to Excel
# ===========================

output_file = "correlation_results.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    pearson_corr.to_excel(writer, sheet_name="Pearson_Correlation")
    pearson_p.to_excel(writer, sheet_name="Pearson_PValues")
    spearman_corr.to_excel(writer, sheet_name="Spearman_Correlation")
    spearman_p.to_excel(writer, sheet_name="Spearman_PValues")

print(f"\nResults saved to '{output_file}'")

# ===========================
# Pearson Heatmap
# ===========================

plt.figure(figsize=(8,6))
plt.imshow(pearson_corr, interpolation="nearest")
plt.colorbar()
plt.xticks(range(len(variables)), variables, rotation=45, ha="right")
plt.yticks(range(len(variables)), variables)
plt.title("Pearson Correlation Heatmap")
plt.tight_layout()
plt.savefig("pearson_heatmap.png", dpi=300)
plt.close()

# ===========================
# Spearman Heatmap
# ===========================

plt.figure(figsize=(8,6))
plt.imshow(spearman_corr, interpolation="nearest")
plt.colorbar()
plt.xticks(range(len(variables)), variables, rotation=45, ha="right")
plt.yticks(range(len(variables)), variables)
plt.title("Spearman Correlation Heatmap")
plt.tight_layout()
plt.savefig("spearman_heatmap.png", dpi=300)
plt.close()

print("\nHeatmaps saved successfully.")