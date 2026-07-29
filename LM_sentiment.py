import os
import re
import pandas as pd

# -----------------------------
# 1. File and folder setup
# -----------------------------

dictionary_file = "Loughran-McDonald_MasterDictionary_1993-2025.csv"
input_folder = "cleaned_text"

# -----------------------------
# 2. Load LM Dictionary
# -----------------------------

lm_df = pd.read_csv(dictionary_file)

print("Dictionary loaded successfully!")
print("Total dictionary words:", len(lm_df))

# Convert words to uppercase for matching
lm_df["Word"] = lm_df["Word"].astype(str).str.upper()

# LM dictionary marks sentiment words with non-zero values
positive_words = set(
    lm_df.loc[lm_df["Positive"] > 0, "Word"]
)

negative_words = set(
    lm_df.loc[lm_df["Negative"] > 0, "Word"]
)

print("Positive words:", len(positive_words))
print("Negative words:", len(negative_words))

# -----------------------------
# 3. Sentiment Analysis
# -----------------------------

results = []

files = sorted([
    file for file in os.listdir(input_folder)
    if file.lower().endswith(".txt")
])

print("\nStarting Loughran-McDonald sentiment analysis...\n")

for filename in files:

    file_path = os.path.join(
        input_folder,
        filename
    )

    # Read cleaned transcript
    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        text = file.read()

    # Extract alphabetic words
    # Convert to uppercase to match LM dictionary
    words = re.findall(
        r"\b[A-Za-z]+\b",
        text.upper()
    )

    total_words = len(words)

    # Count positive and negative financial words
    positive_count = sum(
        1 for word in words
        if word in positive_words
    )

    negative_count = sum(
        1 for word in words
        if word in negative_words
    )

    # Calculate ratios
    positive_ratio = (
        positive_count / total_words
        if total_words > 0 else 0
    )

    negative_ratio = (
        negative_count / total_words
        if total_words > 0 else 0
    )

    # Net sentiment normalized by total words
    net_sentiment = (
        (positive_count - negative_count)
        / total_words
        if total_words > 0 else 0
    )

    # Tone score normalized by sentiment words
    sentiment_words = positive_count + negative_count

    tone_score = (
        (positive_count - negative_count)
        / sentiment_words
        if sentiment_words > 0 else 0
    )

    results.append({
        "File": filename,
        "Total_Words": total_words,
        "Positive_Count": positive_count,
        "Negative_Count": negative_count,
        "Positive_Ratio": positive_ratio,
        "Negative_Ratio": negative_ratio,
        "Net_Sentiment": net_sentiment,
        "Tone_Score": tone_score
    })

    print(
        f"✅ ANALYZED: {filename} "
        f"| Positive: {positive_count} "
        f"| Negative: {negative_count} "
        f"| Net: {net_sentiment:.6f} "
        f"| Tone: {tone_score:.4f}"
    )

# -----------------------------
# 4. Create Results DataFrame
# -----------------------------

results_df = pd.DataFrame(results)

# -----------------------------
# 5. Save Results
# -----------------------------

output_file = "lm_sentiment_results.xlsx"

results_df.to_excel(
    output_file,
    index=False
)

# -----------------------------
# 6. Summary
# -----------------------------

print("\n-----------------------------")
print("LM SENTIMENT ANALYSIS COMPLETE")
print("-----------------------------")

print("Transcripts analyzed:", len(results_df))

print(
    "Average net sentiment:",
    results_df["Net_Sentiment"].mean()
)

print(
    "Average tone score:",
    results_df["Tone_Score"].mean()
)

print(
    "\nResults saved as:",
    output_file
)