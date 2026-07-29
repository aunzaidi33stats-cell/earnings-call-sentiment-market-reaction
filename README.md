# Earnings Call Sentiment & Market Reaction Analysis

## Project Overview

This project analyzes whether sentiment expressed during corporate earnings calls is associated with short-term stock market reactions in major Indian IT companies.

Earnings call transcripts were analyzed using both dictionary-based sentiment analysis and FinBERT. The resulting sentiment measures were combined with stock market data to examine abnormal returns over 1-day, 3-day, and 5-day event windows.

The project combines **Python, NLP, statistical analysis, event-study methodology, and Power BI** to create an end-to-end financial data analytics workflow.

---

## Companies Analyzed

- TCS
- Infosys
- HCLTech
- Wipro
- Tech Mahindra

The final dataset contains **40 earnings call observations**.

---

## Project Workflow

Earnings Call Transcripts  
↓  
Text Cleaning & Preprocessing  
↓  
Dictionary-Based Sentiment Analysis  
↓  
FinBERT Sentiment Analysis  
↓  
Stock Market Data Collection  
↓  
Event Study & Abnormal Returns  
↓  
Statistical Analysis  
↓  
Power BI Dashboard

---

## Tools & Technologies

- **Python**
- **Pandas & NumPy**
- **FinBERT**
- **NLTK / Financial Sentiment Dictionary**
- **Statsmodels**
- **SciPy**
- **Matplotlib**
- **yfinance**
- **Excel**
- **Power BI**
- **GitHub**

---

## Sentiment Measures

### Net Sentiment
Dictionary-based sentiment measure calculated from positive and negative financial language within earnings call transcripts.

### FinBERT Sentiment Score
Transformer-based financial sentiment measure generated using FinBERT.

### Tone Score
An additional dictionary-based sentiment measure used during preliminary analysis. VIF analysis identified strong multicollinearity with Net Sentiment, so Tone Score was excluded from the final regression specification.

---

## Market Reaction

Short-term market reaction was measured using abnormal returns across three event windows:

- **AR (1D)** — 1-day abnormal return
- **AR (3D)** — 3-day abnormal return
- **AR (5D)** — 5-day abnormal return

---

## Statistical Analysis

The project includes:

- Descriptive statistics
- Pearson correlation
- Spearman rank correlation
- Variance Inflation Factor (VIF)
- Ordinary Least Squares (OLS) regression
- Residual analysis
- Q-Q plots
- Jarque-Bera normality testing
- Breusch-Pagan heteroskedasticity testing
- Durbin-Watson autocorrelation testing

---

## Regression Results

| Model | Observations | R² | Adjusted R² | F-statistic | Prob. (F) |
|---|---:|---:|---:|---:|---:|
| AR (1D) | 40 | 0.2226 | 0.1806 | 5.2969 | 0.0095 |
| AR (3D) | 40 | 0.1756 | 0.1311 | 3.9418 | 0.0281 |
| AR (5D) | 39 | 0.1737 | 0.1278 | 3.7847 | 0.0322 |

All three overall regression models were statistically significant at the **5% level**.

The 1-day model produced the highest R², suggesting that earnings call sentiment had greater explanatory power for immediate market reaction than for the longer event windows.

---

## Key Findings

- Earnings call sentiment was generally positive across the sample.
- Average abnormal returns were negative across the three event windows.
- The overall OLS models were statistically significant for the 1-day, 3-day, and 5-day windows.
- The **1-day model showed the highest explanatory power (R² = 0.2226)**.
- Model explanatory power declined for the longer event windows.
- VIF analysis identified substantial overlap between Net Sentiment and Tone Score, leading to the exclusion of Tone Score from the final regression specification.
- Regression diagnostics were performed to evaluate model assumptions.

---

## Power BI Dashboard

A three-page interactive Power BI dashboard was developed to explore sentiment patterns and short-term market reactions.

### Page 1 — Executive Overview

Provides key KPIs, company-level sentiment comparisons, abnormal returns, and interactive company and quarter filters.

![Executive Overview](dashboard_pg_1.png)

### Page 2 — Sentiment Analysis

Analyzes company-wise and quarterly patterns in Net Sentiment and FinBERT sentiment scores.

![Sentiment Analysis](dashboard_pg_2.png)

### Page 3 — Market Reaction

Examines 1-day, 3-day, and 5-day abnormal returns and the relationship between earnings call sentiment and market reaction.

![Market Reaction](dashboard_pg_3.png)



## Repository Contents

- Python scripts for data cleaning and analysis
- FinBERT sentiment analysis
- Dictionary-based sentiment analysis
- Stock market data collection
- Event-study calculations
- Statistical analysis scripts
- Regression diagnostics
- Final analytical dataset
- Statistical results
- Correlation heatmaps
- Q-Q and residual diagnostic plots
- Power BI dashboard
- Dashboard screenshots

---

## Limitations

The study uses a relatively small sample of 40 earnings calls from five Indian IT companies. Market reactions may also be affected by macroeconomic news, industry developments, and other company-specific information not included in the models.

Future work could extend the analysis to additional companies, industries, and time periods and incorporate further financial and macroeconomic control variables.

---

## Author

**Aun Zaidi**  
B.Sc. (Hons.) Statistics  
Ramanujan College, University of Delhi

Interested in Data Analytics, Financial Analytics, NLP, and Business Intelligence.
