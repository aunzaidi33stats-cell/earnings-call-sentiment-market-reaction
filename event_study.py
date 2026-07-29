import os
import pandas as pd

print("=" * 70)
print("EVENT STUDY - STAGE 2: EVENT IDENTIFICATION")
print("=" * 70)

# ==========================================================
# File Paths
# ==========================================================

MASTER_FILE = "master_dataset.xlsx"

STOCK_FILES = {
    "TCS": "stock_data/TCS_stock.xlsx",
    "INFOSYS": "stock_data/INFY_stock.xlsx",
    "HCLTECH": "stock_data/HCLTECH_stock.xlsx",
    "WIPRO": "stock_data/WIPRO_stock.xlsx",
    "TECH MAHINDRA": "stock_data/TECHM_stock.xlsx"
}

NIFTY_FILE = "stock_data/NIFTY_IT_stock.xlsx"

# ==========================================================
# Load Master Dataset
# ==========================================================

master = pd.read_excel(MASTER_FILE)
master["Earnings Call Date"] = pd.to_datetime(master["Earnings Call Date"])

# ==========================================================
# Load Stock Data
# ==========================================================

stocks = {}

for company, path in STOCK_FILES.items():

    df = pd.read_excel(path)

    df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

    df["Date"] = pd.to_datetime(df["Date"])

    df = df.sort_values("Date").reset_index(drop=True)

    stocks[company] = df

# ==========================================================
# Load Nifty IT
# ==========================================================

nifty = pd.read_excel(NIFTY_FILE)

nifty = nifty.loc[:, ~nifty.columns.str.contains("^Unnamed")]

nifty["Date"] = pd.to_datetime(nifty["Date"])

nifty = nifty.sort_values("Date").reset_index(drop=True)

# ==========================================================
# Helper Function
# ==========================================================

def find_event_day(df, call_date):
    """
    Returns:
        trading_date
        closing_price
        row_index
    """

    future = df[df["Date"] >= call_date]

    if future.empty:
        return None, None, None

    idx = future.index[0]

    return (
        future.iloc[0]["Date"],
        future.iloc[0]["Close"],
        idx
    )

# ==========================================================
# Event Identification
# ==========================================================

event_dates = []
stock_closes = []
nifty_closes = []

stock_indices = []
nifty_indices = []

errors = []

print("\nFinding event trading days...\n")

for i, row in master.iterrows():

    company = row["Company"].strip().upper()

    call_date = row["Earnings Call Date"]

    print(f"{i+1:02d}/40  {company:<15} {call_date.date()}")

    try:

        stock_date, stock_close, stock_idx = find_event_day(
            stocks[company],
            call_date
        )

        nifty_date, nifty_close, nifty_idx = find_event_day(
            nifty,
            call_date
        )

        if stock_date is None or nifty_date is None:
            raise ValueError("No trading day found.")

        event_dates.append(stock_date)

        stock_closes.append(stock_close)

        nifty_closes.append(nifty_close)

        stock_indices.append(stock_idx)

        nifty_indices.append(nifty_idx)

    except Exception as e:

        event_dates.append(pd.NaT)

        stock_closes.append(None)

        nifty_closes.append(None)

        stock_indices.append(None)

        nifty_indices.append(None)

        errors.append({
            "Company": company,
            "Call_Date": call_date,
            "Error": str(e)
        })

# ==========================================================
# Add Columns
# ==========================================================

master["Event_Trading_Date"] = event_dates
master["Stock_Event_Close"] = stock_closes
master["Nifty_Event_Close"] = nifty_closes

master["Stock_Event_Index"] = stock_indices
master["Nifty_Event_Index"] = nifty_indices

# ==========================================================
# Validation
# ==========================================================

print("\nValidation Summary")
print("-" * 40)

print("Total Events :", len(master))
print("Successful   :", len(master) - len(errors))
print("Errors       :", len(errors))

if errors:

    pd.DataFrame(errors).to_excel(
        "event_errors.xlsx",
        index=False
    )

    print("\nEvent errors saved to event_errors.xlsx")

# ==========================================================
# Save
# ==========================================================

master.to_excel(MASTER_FILE, index=False)

print("\nPreview:\n")

print(
    master[
        [
            "Company",
            "Quarter",
            "Earnings Call Date",
            "Event_Trading_Date",
            "Stock_Event_Close",
            "Nifty_Event_Close"
        ]
    ].head()
)

print("\n" + "=" * 70)
print("STAGE 2 COMPLETED SUCCESSFULLY")
print("=" * 70)

# ==========================================================
# STAGE 3 - RETURN CALCULATION
# ==========================================================

print("\nCalculating returns...\n")

# -----------------------------
# Helper Function
# -----------------------------

def calculate_return(df, start_index, days):

    try:

        start_price = df.loc[start_index, "Close"]
        end_price = df.loc[start_index + days, "Close"]

        return round(((end_price - start_price) / start_price) * 100, 3)

    except:

        return None

# -----------------------------
# Lists
# -----------------------------

stock_r1 = []
stock_r3 = []
stock_r5 = []

nifty_r1 = []
nifty_r3 = []
nifty_r5 = []

# -----------------------------
# Loop through events
# -----------------------------

for _, row in master.iterrows():

    company = row["Company"].strip().upper()

    stock_df = stocks[company]

    stock_index = row["Stock_Event_Index"]
    nifty_index = row["Nifty_Event_Index"]

    if pd.isna(stock_index) or pd.isna(nifty_index):

        stock_r1.append(None)
        stock_r3.append(None)
        stock_r5.append(None)

        nifty_r1.append(None)
        nifty_r3.append(None)
        nifty_r5.append(None)

        continue

    stock_index = int(stock_index)
    nifty_index = int(nifty_index)

    stock_r1.append(calculate_return(stock_df, stock_index, 1))
    stock_r3.append(calculate_return(stock_df, stock_index, 3))
    stock_r5.append(calculate_return(stock_df, stock_index, 5))

    nifty_r1.append(calculate_return(nifty, nifty_index, 1))
    nifty_r3.append(calculate_return(nifty, nifty_index, 3))
    nifty_r5.append(calculate_return(nifty, nifty_index, 5))

# ==========================================================
# Add Columns
# ==========================================================

master["Return_1D"] = stock_r1
master["Return_3D"] = stock_r3
master["Return_5D"] = stock_r5

master["NiftyIT_1D"] = nifty_r1
master["NiftyIT_3D"] = nifty_r3
master["NiftyIT_5D"] = nifty_r5

# ==========================================================
# Save
# ==========================================================

master.to_excel(MASTER_FILE, index=False)

# ==========================================================
# Summary
# ==========================================================

print("\nReturn Calculation Summary")
print("-" * 40)

print("Return_1D Missing :", master["Return_1D"].isna().sum())
print("Return_3D Missing :", master["Return_3D"].isna().sum())
print("Return_5D Missing :", master["Return_5D"].isna().sum())

print("\nPreview:\n")

print(
    master[
        [
            "Company",
            "Quarter",
            "Return_1D",
            "Return_3D",
            "Return_5D",
            "NiftyIT_1D",
            "NiftyIT_3D",
            "NiftyIT_5D"
        ]
    ].head()
)

print("\n" + "=" * 70)
print("STAGE 3 COMPLETED SUCCESSFULLY")
print("=" * 70)

# ==========================================================
# STAGE 4 - ABNORMAL RETURNS
# ==========================================================

print("\nCalculating abnormal returns...\n")

# ----------------------------------------------------------
# Calculate Abnormal Returns
# ----------------------------------------------------------

master["Abnormal_1D"] = (
    master["Return_1D"] - master["NiftyIT_1D"]
).round(3)

master["Abnormal_3D"] = (
    master["Return_3D"] - master["NiftyIT_3D"]
).round(3)

master["Abnormal_5D"] = (
    master["Return_5D"] - master["NiftyIT_5D"]
).round(3)

# ----------------------------------------------------------
# Save
# ----------------------------------------------------------

master.to_excel(MASTER_FILE, index=False)

# ----------------------------------------------------------
# Summary
# ----------------------------------------------------------

print("\nAbnormal Return Summary")
print("-" * 40)

print("Abnormal_1D Missing :", master["Abnormal_1D"].isna().sum())
print("Abnormal_3D Missing :", master["Abnormal_3D"].isna().sum())
print("Abnormal_5D Missing :", master["Abnormal_5D"].isna().sum())

print("\nPreview:\n")

print(
    master[
        [
            "Company",
            "Quarter",
            "Abnormal_1D",
            "Abnormal_3D",
            "Abnormal_5D"
        ]
    ].head()
)

print("\n" + "=" * 70)
print("STAGE 4 COMPLETED SUCCESSFULLY")
print("=" * 70)

# ==========================================================
# STAGE 5 - CUMULATIVE ABNORMAL RETURNS & FINAL VALIDATION
# ==========================================================

print("\nCalculating Cumulative Abnormal Returns...\n")

# ----------------------------------------------------------
# CAR Calculation
# ----------------------------------------------------------

# Since the abnormal returns are cumulative over the event
# window (1D, 3D, 5D), we use them directly as the CARs
# for those windows.

master["CAR_1D"] = master["Abnormal_1D"]
master["CAR_3D"] = master["Abnormal_3D"]
master["CAR_5D"] = master["Abnormal_5D"]

# ----------------------------------------------------------
# Final Validation
# ----------------------------------------------------------

print("Final Validation")
print("-" * 50)

important_columns = [
    "Net_Sentiment",
    "Tone_Score",
    "Sentiment_Score",
    "Return_1D",
    "Return_3D",
    "Return_5D",
    "Abnormal_1D",
    "Abnormal_3D",
    "Abnormal_5D",
    "CAR_1D",
    "CAR_3D",
    "CAR_5D"
]

validation = []

for col in important_columns:

    missing = master[col].isna().sum()

    validation.append({
        "Column": col,
        "Missing Values": missing
    })

validation_df = pd.DataFrame(validation)

print(validation_df)

# ----------------------------------------------------------
# Save Validation Report
# ----------------------------------------------------------

validation_df.to_excel(
    "event_study_validation.xlsx",
    index=False
)

# ----------------------------------------------------------
# Save Final Dataset
# ----------------------------------------------------------

master.to_excel(
    "master_dataset.xlsx",
    index=False
)

# ----------------------------------------------------------
# Summary Statistics
# ----------------------------------------------------------

print("\nSummary Statistics")
print("-" * 50)

summary_columns = [
    "Return_1D",
    "Return_3D",
    "Return_5D",
    "Abnormal_1D",
    "Abnormal_3D",
    "Abnormal_5D"
]

print(master[summary_columns].describe().round(3))

print("\nFiles Created:")
print("✓ master_dataset.xlsx")
print("✓ event_study_validation.xlsx")

print("\n" + "=" * 70)
print("EVENT STUDY COMPLETED SUCCESSFULLY")
print("=" * 70)