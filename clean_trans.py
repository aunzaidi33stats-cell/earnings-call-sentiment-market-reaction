import os
import re
import pandas as pd

# -----------------------------
# 1. Folder setup
# -----------------------------

input_folder = "extracted_text"
output_folder = "cleaned_text"

os.makedirs(output_folder, exist_ok=True)


# -----------------------------
# 2. Cleaning function
# -----------------------------

def clean_transcript(text):

    # Remove common page number patterns
    text = re.sub(
        r'(?im)^\s*page\s+\d+\s*(?:of\s+\d+)?\s*$',
        ' ',
        text
    )

    # Remove standalone page numbers
    text = re.sub(
        r'(?m)^\s*\d{1,3}\s*$',
        ' ',
        text
    )

    # Remove URLs
    text = re.sub(
        r'https?://\S+|www\.\S+',
        ' ',
        text
    )

    # Remove email addresses
    text = re.sub(
        r'\S+@\S+',
        ' ',
        text
    )

    # Replace repeated whitespace with one space
    text = re.sub(
        r'\s+',
        ' ',
        text
    )

    # Remove spaces at beginning/end
    text = text.strip()

    return text


# -----------------------------
# 3. Process all transcripts
# -----------------------------

results = []

files = [
    file for file in os.listdir(input_folder)
    if file.lower().endswith(".txt")
]

print("Starting transcript cleaning...\n")

for filename in files:

    input_path = os.path.join(
        input_folder,
        filename
    )

    output_path = os.path.join(
        output_folder,
        filename
    )

    # Read raw transcript
    with open(
        input_path,
        "r",
        encoding="utf-8"
    ) as file:

        raw_text = file.read()

    # Clean transcript
    cleaned_text = clean_transcript(raw_text)

    # Save cleaned transcript
    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(cleaned_text)

    raw_words = len(raw_text.split())
    cleaned_words = len(cleaned_text.split())

    results.append({
        "File": filename,
        "Raw_Words": raw_words,
        "Cleaned_Words": cleaned_words,
        "Words_Removed": raw_words - cleaned_words
    })

    print(
        f"✅ CLEANED: {filename} "
        f"| Raw: {raw_words} "
        f"| Cleaned: {cleaned_words}"
    )


# -----------------------------
# 4. Cleaning report
# -----------------------------

report_df = pd.DataFrame(results)

report_df.to_excel(
    "transcript_cleaning_report.xlsx",
    index=False
)

print("\n-----------------------------")
print("CLEANING COMPLETE")
print("-----------------------------")

print("Files cleaned:", len(report_df))

print(
    "Total raw words:",
    report_df["Raw_Words"].sum()
)

print(
    "Total cleaned words:",
    report_df["Cleaned_Words"].sum()
)

print(
    "Total words removed:",
    report_df["Words_Removed"].sum()
)

print(
    "\nCleaning report saved as:",
    "transcript_cleaning_report.xlsx"
)