import pandas as pd

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_excel("data/processed/sales_cleaned.xlsx")

total_rows = len(df)

# -----------------------------
# SUMMARY
# -----------------------------
summary = pd.DataFrame({
    "metric": ["total_rows", "total_columns"],
    "value": [df.shape[0], df.shape[1]]
})

# -----------------------------
# MISSING VALUES (WHO + HOW MANY)
# -----------------------------
missing_summary = pd.DataFrame({
    "column": df.columns,
    "missing_rows": df.isna().sum(),
})

missing_summary["missing_percentage"] = (
    missing_summary["missing_rows"] / total_rows * 100
).round(2)

# -----------------------------
# BUSINESS ISSUES
# -----------------------------
issues = pd.DataFrame({
    "issue": [
        "units_sold_present_but_sales_zero",
        "negative_profit",
        "missing_order_date"
    ],
    "affected_rows": [
        ((df["units_sold"].notna()) & (df["sales_amount"] == 0)).sum(),
        (df["profit"] < 0).sum(),
        df["order_date"].isna().sum()
    ]
})

issues["percentage"] = (
    issues["affected_rows"] / total_rows * 100
).round(2)

# -----------------------------
# ROW LEVEL FLAGS (WHO EXACTLY)
# -----------------------------
row_flags = df[[
    "order_id",
    "product_name"
]].copy()

row_flags["missing_units_sold"] = df["units_sold"].isna()
row_flags["missing_unit_price"] = df["unit_price"].isna()
row_flags["missing_discount"] = df["discount_%"].isna()
row_flags["missing_order_date"] = df["order_date"].isna()
row_flags["negative_profit"] = df["profit"] < 0

# -----------------------------
# WRITE REPORT
# -----------------------------
with pd.ExcelWriter("FINAL_DATA_QUALITY_REPORT.xlsx", engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="summary", index=False)
    missing_summary.to_excel(writer, sheet_name="missing_values", index=False)
    issues.to_excel(writer, sheet_name="issues", index=False)
    row_flags.to_excel(writer, sheet_name="who_is_affected", index=False)

print("REPORT CREATED: FINAL_DATA_QUALITY_REPORT.xlsx")
