import pandas as pd

df = pd.read_csv("data/retail_sales_raw.csv", dtype=str)

print("=== SHAPE ===")
print(df.shape)

print("\n=== COLUMNS ===")
print(df.columns.tolist())

print("\n=== NULL VALUES PER COLUMN ===")
print(df.isna().sum())

print("\n=== BLANK OR WHITESPACE-ONLY VALUES PER COLUMN ===")
print(df.apply(lambda s: s.fillna("").str.strip().eq("")).sum())

print("\n=== EXACT DUPLICATE ROWS ===")
print(df.duplicated().sum())

print("\n=== DUPLICATE FIRST-COLUMN IDS ===")
print(df.iloc[:, 0].duplicated().sum())

print("\n=== VALUE COUNTS FOR LOW-CARDINALITY COLUMNS ===")
for col in df.columns:
    if df[col].nunique(dropna=False) <= 20:
        print(f"\n--- {col} ---")
        print(df[col].value_counts(dropna=False))

print("\n=== ROWS CONTAINING 'ERROR' OR 'UNKNOWN' ===")
mask = df.apply(lambda s: s.astype(str).str.upper().isin(["ERROR", "UNKNOWN", "NAN", "NONE"])).any(axis=1)
print(mask.sum())