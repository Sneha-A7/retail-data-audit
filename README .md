# Cafe Sales Data Quality Audit

A data quality audit of 10,000 cafe transactions from 2023, using Excel, MySQL, and Python.

The project measures invalid values in each column, recovers the ones that can be recovered using rules from the data, and reports what remains unfixable.

## Key results

| Column | Invalid before | Invalid after | Reduction |
|---|---|---|---|
| Quantity | 479 | 23 | 95.2% |
| Price Per Unit | 533 | 54 | 89.9% |
| Total Spent | 502 | 23 | 95.4% |

- Recovered 479 prices, 456 quantities, and 479 totals.
- 969 transactions have no usable item name and could not be recovered.
- Payment Method and Location have no recovery rule and remain marked Unknown.

## Data

`data/retail_sales_raw.csv` is the original file, from the Kaggle dataset
*Cafe Sales (Dirty Data for Cleaning Training)* by ahmedmohamed2003.
The raw file is never edited.

## Tools

- Excel: profiling and the Issues Log
- MySQL 8 and SQL: independent audit of the same counts
- Python 3.12, pandas, matplotlib: cleaning, recovery, scoring, and charting

## Project structure

    data/       raw and cleaned CSV files
    excel/      profiling workbook with the Issues Log
    python/     profile.py and clean_and_score.py
    sql/        01_schema.sql and 02_audit.sql
    outputs/    summary, scorecard, and chart

## How to reproduce

1. Profile the raw data:
   `python python/profile.py`
2. Create the database and table: run `sql/01_schema.sql` in MySQL Workbench, then import `data/retail_sales_raw.csv` into `raw_sales` with the Table Data Import Wizard.
3. Run the audit: run `sql/02_audit.sql`. The mismatch count should be 0.
4. Clean and score:
   `python python/clean_and_score.py`
   This writes `data/clean_sales.csv`, `outputs/quality_scorecard.csv`, and `outputs/quality_chart.png`.

## Recovery rules

- Price Per Unit is filled from a fixed price list, since each item has one price.
- Quantity = Total Spent ÷ Price Per Unit.
- Total Spent = Quantity × Price Per Unit.
- Recovery runs in that order.
- Item is not recovered from price, because two items share each of the prices 3.0 and 4.0.

See `outputs/summary.md` for the full write-up and recommendations.