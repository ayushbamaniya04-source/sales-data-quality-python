import pandas as pd
from pathlib import Path

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "sales_raw.csv"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "sales_cleaned.xlsx"

# -----------------------------
# Load raw data
# -----------------------------
df = pd.read_csv(RAW_DATA_PATH)

# -----------------------------
# Standardize column names
# -----------------------------
df.columns = df.columns.str.strip().str.lower()

# -----------------------------
# Clean city names
# -----------------------------
if "city" in df.columns:
    df["city"] = (
        df["city"]
        .astype(str)
        .str.lower()
        .str.strip()
        .replace({
            "hyd": "hyderabad",
            "hyderbad": "hyderabad",
            "bengaluru": "bangalore"
        })
    )

# -----------------------------
# Parse order date safely
# -----------------------------
if "order_date" in df.columns:
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

# -----------------------------
# IMPORTANT BUSINESS RULE
# Order ID is NOT unique.
# Each row represents a line item.
# Do NOT remove duplicates on order_id.
# -----------------------------

# -----------------------------
# Export cleaned data
# -----------------------------
df.to_excel(OUTPUT_PATH, index=False)

print("✅ Data cleaning complete. Clean Excel file generated.")

