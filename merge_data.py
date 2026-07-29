import pandas as pd

print("=" * 60)
print("MERGING DATASETS")
print("=" * 60)

# ----------------------------------------------------
# 1. Load Files
# ----------------------------------------------------

tracker = pd.read_excel("earnings_call_transcript_tracker.xlsx")
lm = pd.read_excel("lm_sentiment_results.xlsx")
finbert = pd.read_excel("finbert_sentiment_results.xlsx")

print("✓ All Excel files loaded successfully.\n")

# ----------------------------------------------------
# 2. Clean Tracker Columns
# ----------------------------------------------------

tracker["Company"] = tracker["Company"].astype(str).str.strip()
tracker["Quarter"] = tracker["Quarter"].astype(str).str.strip()
tracker["Financial Year"] = tracker["Financial Year"].astype(str).str.strip()

# ----------------------------------------------------
# 3. Create File Column
# ----------------------------------------------------

tracker["File"] = (
    tracker["Company"]
    .str.replace(" ", "_", regex=False)
    + "_"
    + tracker["Quarter"]
    + "_"
    + tracker["Financial Year"]
    + ".txt"
)

# ----------------------------------------------------
# 4. Clean File Columns
# ----------------------------------------------------

tracker["File"] = tracker["File"].astype(str).str.strip()
lm["File"] = lm["File"].astype(str).str.strip()
finbert["File"] = finbert["File"].astype(str).str.strip()

# ----------------------------------------------------
# 5. Check Matching Files
# ----------------------------------------------------

tracker_files = set(tracker["File"])
lm_files = set(lm["File"])
finbert_files = set(finbert["File"])

missing_lm = tracker_files - lm_files
missing_finbert = tracker_files - finbert_files

print("Tracker Files :", len(tracker_files))
print("LM Files      :", len(lm_files))
print("FinBERT Files :", len(finbert_files))
print()

if missing_lm:
    print("Files missing in LM:")
    for file in sorted(missing_lm):
        print(file)

if missing_finbert:
    print("Files missing in FinBERT:")
    for file in sorted(missing_finbert):
        print(file)

if not missing_lm and not missing_finbert:
    print("✓ All filenames match perfectly.\n")

# ----------------------------------------------------
# 6. Merge LM Results
# ----------------------------------------------------

master = tracker.merge(
    lm,
    on="File",
    how="left"
)

# ----------------------------------------------------
# 7. Merge FinBERT Results
# ----------------------------------------------------

master = master.merge(
    finbert,
    on="File",
    how="left",
    suffixes=("_LM", "_FinBERT")
)

# ----------------------------------------------------
# 8. Save Master Dataset
# ----------------------------------------------------

master.to_excel(
    "master_dataset.xlsx",
    index=False
)

# ----------------------------------------------------
# 9. Summary
# ----------------------------------------------------

print("=" * 60)
print("MASTER DATASET CREATED")
print("=" * 60)

print(f"Rows    : {len(master)}")
print(f"Columns : {len(master.columns)}")

print("\nFirst 5 Rows:\n")
print(master.head())

# ----------------------------------------------------
# 10. Check Missing Values
# ----------------------------------------------------

print("\nChecking important columns...\n")

important_columns = [
    "Net_Sentiment",
    "Tone_Score",
    "Sentiment_Score",
    "Final_Label"
]

for col in important_columns:

    if col in master.columns:

        print(
            f"{col:<20} Missing = "
            f"{master[col].isna().sum()}"
        )

print("\n✓ Master dataset saved as 'master_dataset.xlsx'")
print("=" * 60)