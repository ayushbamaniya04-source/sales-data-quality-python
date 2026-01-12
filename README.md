# Sales Data Cleaning & Data Quality Report (Python)

## Overview
This project demonstrates a Python-based workflow for cleaning messy sales data
and generating a comprehensive data quality report.

The focus is on:
- Non-destructive data cleaning
- Preserving one-to-many order relationships
- Explicit reporting of missing values and business-rule issues

## What This Project Does
1. Cleans raw sales data using Python (pandas)
2. Outputs a clean Excel file suitable for analysis
3. Generates a data quality report that shows:
   - What data is missing
   - How severe the issues are
   - Which specific rows are affected

## Tools Used
- Python
- pandas
- openpyxl

## Outputs
- `sales_cleaned.xlsx`
- `FINAL_DATA_QUALITY_REPORT.xlsx`

## Notes
This project intentionally avoids auto-fixing business data.
Instead, it surfaces issues clearly so stakeholders can make informed decisions.
