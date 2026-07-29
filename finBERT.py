import os
import re
import torch
import pandas as pd

from scipy.special import softmax
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# ==========================================================
# SETTINGS
# ==========================================================

INPUT_FOLDER = "cleaned_text"
OUTPUT_FILE = "finbert_sentiment_results.xlsx"

MODEL_NAME = "ProsusAI/finbert"

CHUNK_SIZE = 450

# ==========================================================
# DEVICE
# ==========================================================

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

print(f"\nUsing device: {device}")

# ==========================================================
# LOAD MODEL
# ==========================================================

print("\nLoading FinBERT...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)

model.to(device)

model.eval()

print("FinBERT Loaded Successfully!\n")

# ==========================================================
# GET FILES
# ==========================================================

files = sorted([
    f for f in os.listdir(INPUT_FOLDER)
    if f.endswith(".txt")
])

print(f"Found {len(files)} transcripts\n")

results = []

# ==========================================================
# LOOP
# ==========================================================

for file_number, filename in enumerate(files, start=1):

    print(f"\n[{file_number}/{len(files)}] {filename}")

    path = os.path.join(INPUT_FOLDER, filename)

    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    text = re.sub(r"\s+", " ", text).strip()

    # -----------------------------------------
    # TOKENIZE WHOLE DOCUMENT
    # -----------------------------------------

    token_ids = tokenizer(
        text,
        add_special_tokens=False,
        return_attention_mask=False,
        return_token_type_ids=False
    )["input_ids"]

    # -----------------------------------------
    # CREATE CHUNKS
    # -----------------------------------------

    chunks = [
        token_ids[i:i+CHUNK_SIZE]
        for i in range(
            0,
            len(token_ids),
            CHUNK_SIZE
        )
    ]

    total_tokens = 0

    weighted_positive = 0
    weighted_neutral = 0
    weighted_negative = 0

    # -----------------------------------------
    # PROCESS EACH CHUNK
    # -----------------------------------------

    for chunk in chunks:

        chunk_length = len(chunk)

        input_ids = torch.tensor(
            [[tokenizer.cls_token_id] +
             chunk +
             [tokenizer.sep_token_id]]
        ).to(device)

        attention_mask = torch.ones_like(input_ids).to(device)

        with torch.no_grad():

            outputs = model(
                input_ids=input_ids,
                attention_mask=attention_mask
            )

        probabilities = softmax(
            outputs.logits.cpu().numpy()[0]
        )

        # FinBERT labels
        # 0 = negative
        # 1 = neutral
        # 2 = positive

        negative = float(probabilities[0])
        neutral = float(probabilities[1])
        positive = float(probabilities[2])

        weighted_positive += positive * chunk_length
        weighted_neutral += neutral * chunk_length
        weighted_negative += negative * chunk_length

        total_tokens += chunk_length

    # -----------------------------------------
    # FINAL SCORES
    # -----------------------------------------

    positive_score = weighted_positive / total_tokens
    neutral_score = weighted_neutral / total_tokens
    negative_score = weighted_negative / total_tokens

    sentiment_score = positive_score - negative_score

    if positive_score >= neutral_score and positive_score >= negative_score:
        label = "Positive"

    elif negative_score >= positive_score and negative_score >= neutral_score:
        label = "Negative"

    else:
        label = "Neutral"

    results.append({

        "File": filename,

        "Chunks": len(chunks),

        "Tokens": total_tokens,

        "Positive_Probability": round(positive_score,6),

        "Neutral_Probability": round(neutral_score,6),

        "Negative_Probability": round(negative_score,6),

        "Sentiment_Score": round(sentiment_score,6),

        "Final_Label": label

    })

    print(
        f"Chunks={len(chunks):2d} | "
        f"Tokens={total_tokens:5d} | "
        f"Score={sentiment_score:.4f} | "
        f"{label}"
    )

# ==========================================================
# SAVE RESULTS
# ==========================================================

results_df = pd.DataFrame(results)

results_df.to_excel(
    OUTPUT_FILE,
    index=False
)

print("\n========================================")
print("FINBERT ANALYSIS COMPLETE")
print("========================================")

print(f"Transcripts analyzed : {len(results_df)}")

print(
    f"Average sentiment : "
    f"{results_df['Sentiment_Score'].mean():.4f}"
)

print(
    f"Positive : "
    f"{(results_df['Final_Label']=='Positive').sum()}"
)

print(
    f"Neutral  : "
    f"{(results_df['Final_Label']=='Neutral').sum()}"
)

print(
    f"Negative : "
    f"{(results_df['Final_Label']=='Negative').sum()}"
)

print(f"\nSaved as: {OUTPUT_FILE}")