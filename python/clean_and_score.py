from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "retail_sales_raw.csv"
CLEAN = ROOT / "data" / "clean_sales.csv"
SCORE = ROOT / "outputs" / "quality_scorecard.csv"
CHART = ROOT / "outputs" / "quality_chart.png"
(ROOT / "outputs").mkdir(exist_ok=True)

PLACEHOLDERS = ["ERROR", "UNKNOWN", ""]
PRICE_LIST = {"Coffee": 2.0, "Tea": 1.5, "Sandwich": 4.0, "Salad": 5.0,
              "Cake": 3.0, "Cookie": 1.0, "Smoothie": 4.0, "Juice": 3.0}

raw = pd.read_csv(RAW, dtype=str)
df = raw.copy()

# 1. Treat blanks and placeholders as missing
for col in df.columns:
    s = df[col].str.strip()
    df[col] = s.mask(s.isin(PLACEHOLDERS))

# 2. Convert numbers
for col in ["Quantity", "Price Per Unit", "Total Spent"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 3. Recover values in order: price, then quantity, then total
price_filled = df["Price Per Unit"].isna().sum()
df["Price Per Unit"] = df["Price Per Unit"].fillna(df["Item"].map(PRICE_LIST))
price_filled -= df["Price Per Unit"].isna().sum()

qty_missing = df["Quantity"].isna()
df["Quantity"] = df["Quantity"].fillna(df["Total Spent"] / df["Price Per Unit"])
qty_filled = qty_missing.sum() - df["Quantity"].isna().sum()

total_missing = df["Total Spent"].isna()
df["Total Spent"] = df["Total Spent"].fillna(df["Quantity"] * df["Price Per Unit"])
total_filled = total_missing.sum() - df["Total Spent"].isna().sum()

# 4. Text fields that can't be recovered
df["Item"] = df["Item"].fillna("Unknown")
for col in ["Payment Method", "Location"]:
    df[col] = df[col].fillna("Unknown")

# 5. Dates
df["Transaction Date"] = pd.to_datetime(df["Transaction Date"],
                                        format="%Y-%m-%d", errors="coerce")

# 6. Remove duplicates by Transaction ID (none expected, kept as a safeguard)
before_dedupe = len(df)
df = df.drop_duplicates(subset="Transaction ID")
print(f"Duplicates removed: {before_dedupe - len(df)}")

df.to_csv(CLEAN, index=False)

print(f"Prices recovered: {price_filled}")
print(f"Quantities recovered: {qty_filled}")
print(f"Totals recovered: {total_filled}")
print(f"Rows left with Unknown item: {(df['Item'] == 'Unknown').sum()}")

# 7. Scorecard: invalid values per column before and after
text_cols = ["Item", "Payment Method", "Location"]
before = {c: int((raw[c].str.strip().isin(PLACEHOLDERS) | raw[c].isna()).sum())
          for c in raw.columns}
after = {c: int((df[c].isna() | (df[c] == "Unknown")).sum()) for c in df.columns}
score = pd.DataFrame({"Before": before, "After": after})
score["Reduction (%)"] = (100 * (score["Before"] - score["After"]) / score["Before"]).round(1)
print(score)
score.to_csv(SCORE)

ax = score[["Before", "After"]].plot(kind="barh", figsize=(10, 6),
                                     color=["#c0392b", "#27ae60"])
ax.set_title("Invalid values per column: before vs after cleaning")
ax.set_xlabel("Number of rows")
plt.tight_layout()
plt.savefig(CHART, dpi=150)
print(f"Saved {CHART}")