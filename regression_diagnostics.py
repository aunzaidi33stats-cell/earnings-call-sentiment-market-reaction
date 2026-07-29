# regression_diagnostics.py

import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.api as sm

from scipy.stats import jarque_bera
from statsmodels.stats.diagnostic import het_breuschpagan

# ===========================
# Load Dataset
# ===========================

df = pd.read_excel("master_dataset.xlsx")

# ===========================
# Independent Variables
# ===========================

X = df[[
    "Net_Sentiment",
    "Sentiment_Score"
]]

X = sm.add_constant(X)

dependent_vars = [
    "Abnormal_1D",
    "Abnormal_3D",
    "Abnormal_5D"
]

writer = pd.ExcelWriter(
    "diagnostic_results.xlsx",
    engine="openpyxl"
)

for y_var in dependent_vars:

    temp = pd.concat([X, df[y_var]], axis=1).dropna()

    y = temp[y_var]
    X_model = temp.drop(columns=[y_var])

    model = sm.OLS(y, X_model).fit()

    residuals = model.resid
    fitted = model.fittedvalues

    # -----------------------
    # Jarque-Bera
    # -----------------------

    jb_stat, jb_p = jarque_bera(residuals)

    # -----------------------
    # Breusch-Pagan
    # -----------------------

    bp = het_breuschpagan(
        residuals,
        X_model
    )

    bp_stat = bp[0]
    bp_p = bp[1]

    # -----------------------
    # Durbin-Watson
    # -----------------------

    dw = sm.stats.stattools.durbin_watson(residuals)

    results = pd.DataFrame({

        "Test":[
            "Jarque-Bera",
            "Breusch-Pagan",
            "Durbin-Watson"
        ],

        "Statistic":[
            jb_stat,
            bp_stat,
            dw
        ],

        "P-value":[
            jb_p,
            bp_p,
            None
        ]

    })

    results.to_excel(
        writer,
        sheet_name=y_var,
        index=False
    )

    # -----------------------
    # Residual vs Fitted
    # -----------------------

    plt.figure(figsize=(6,4))
    plt.scatter(fitted, residuals)
    plt.axhline(0, linestyle="--")
    plt.xlabel("Fitted Values")
    plt.ylabel("Residuals")
    plt.title(f"{y_var} Residual Plot")
    plt.tight_layout()
    plt.savefig(f"{y_var}_ResidualPlot.png")
    plt.close()

    # -----------------------
    # QQ Plot
    # -----------------------

    plt.figure(figsize=(6,4))
    sm.qqplot(
        residuals,
        line="45",
        fit=True
    )
    plt.title(f"{y_var} QQ Plot")
    plt.tight_layout()
    plt.savefig(f"{y_var}_QQPlot.png")
    plt.close()

writer.close()

print("\nRegression diagnostics completed successfully.")