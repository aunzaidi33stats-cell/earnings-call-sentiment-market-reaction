import os
import pandas as pd
import yfinance as yf

print("=" * 70)
print("DOWNLOADING HISTORICAL STOCK PRICE DATA")
print("=" * 70)

# ---------------------------------------------------------
# Create output folder
# ---------------------------------------------------------

os.makedirs("stock_data", exist_ok=True)

# ---------------------------------------------------------
# Stocks to download
# ---------------------------------------------------------

stocks = {
    "TCS": "TCS.NS",
    "INFY": "INFY.NS",
    "HCLTECH": "HCLTECH.NS",
    "WIPRO": "WIPRO.NS",
    "TECHM": "TECHM.NS",
    "NIFTY_IT": "^CNXIT"
}

# ---------------------------------------------------------
# Date Range
# ---------------------------------------------------------

start_date = "2024-03-01"
end_date = "2026-04-30"

# ---------------------------------------------------------
# Download data
# ---------------------------------------------------------

for name, ticker in stocks.items():

    print(f"\nDownloading {name} ({ticker})...")

    try:

        df = yf.download(
            ticker,
            start=start_date,
            end=end_date,
            auto_adjust=True,
            progress=False
        )

        # Check if any data was downloaded
        if df.empty:
            print("No data downloaded.")
            continue

        # Flatten MultiIndex columns (new yfinance versions)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        # Move Date from index to a column
        df.reset_index(inplace=True)

        # Keep only required columns
        required_columns = ["Date", "Open", "High", "Low", "Close", "Volume"]

        available_columns = [col for col in required_columns if col in df.columns]
        df = df[available_columns]

        # Convert Date column to YYYY-MM-DD format
        df["Date"] = pd.to_datetime(df["Date"]).dt.strftime("%Y-%m-%d")

        # Save file
        filename = os.path.join("stock_data", f"{name}_stock.xlsx")
        df.to_excel(filename, index=False)

        print(f"Saved to: {filename}")
        print(f"Rows downloaded: {len(df)}")
        print(df.head(3))

    except Exception as e:

        print(f"Error downloading {name}:")
        print(e)

print("\n" + "=" * 70)
print("DOWNLOAD COMPLETE")
print("=" * 70)