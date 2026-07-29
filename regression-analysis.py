# regression_analysis.py

import pandas as pd
import statsmodels.api as sm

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
    "regression_results.xlsx",
    engine="openpyxl"
)

# ===========================
# Model Summary Table
# ===========================

summary_list = []

for y_var in dependent_vars:

    temp = pd.concat([X, df[y_var]], axis=1).dropna()

    y = temp[y_var]
    X_model = temp.drop(columns=[y_var])

    model = sm.OLS(y, X_model).fit()

    print("\n" + "="*80)
    print(f"Regression Results : {y_var}")
    print("="*80)
    print(model.summary())

    # -------------------------
    # Save coefficient table
    # -------------------------

    coef_table = pd.DataFrame({
        "Coefficient": model.params,
        "Std Error": model.bse,
        "t-value": model.tvalues,
        "p-value": model.pvalues,
        "95% CI Lower": model.conf_int()[0],
        "95% CI Upper": model.conf_int()[1]
    })

    coef_table = coef_table.round(4)

    coef_table.to_excel(
        writer,
        sheet_name=f"{y_var}_Coef"
    )

    # -------------------------
    # Model summary
    # -------------------------

    summary_list.append({

        "Model": y_var,
        "Observations": int(model.nobs),
        "R-squared": round(model.rsquared,4),
        "Adjusted R-squared": round(model.rsquared_adj,4),
        "F-statistic": round(model.fvalue,4),
        "Prob(F-statistic)": round(model.f_pvalue,4),
        "AIC": round(model.aic,4),
        "BIC": round(model.bic,4),
        "Durbin-Watson": round(
            sm.stats.stattools.durbin_watson(model.resid),
            4
        )

    })

# ===========================
# Export Model Summary
# ===========================

summary_df = pd.DataFrame(summary_list)

summary_df.to_excel(
    writer,
    sheet_name="Model_Summary",
    index=False
)

writer.close()

print("\nRegression results saved to 'regression_results.xlsx'")