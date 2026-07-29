# vif_analysis.py

import pandas as pd
from statsmodels.stats.outliers_influence import variance_inflation_factor

# ===========================
# Load Dataset
# ===========================

file_path = "master_dataset.xlsx"
df = pd.read_excel(file_path)

# ===========================
# Independent Variables
# ===========================

X = df[
    [
        "Net_Sentiment",
        "Tone_Score",
        "Sentiment_Score"
    ]
].dropna()

# ===========================
# Calculate VIF
# ===========================

vif = pd.DataFrame()
vif["Variable"] = X.columns
vif["VIF"] = [
    variance_inflation_factor(X.values, i)
    for i in range(X.shape[1])
]

vif["Tolerance"] = 1 / vif["VIF"]

vif = vif.round(4)

print("\nVARIANCE INFLATION FACTOR (VIF)\n")
print(vif)

# ===========================
# Save Results
# ===========================

vif.to_excel("vif_results.xlsx", index=False)

print("\nResults saved to 'vif_results.xlsx'")