import pandas as pd

url = "https://raw.githubusercontent.com/gchandra10/filestorage/refs/heads/main/stock_market.csv"

#REA CSV FROM URL
df = pd.read_csv(url)

# ORGANIZE & CLEAN DATA
print("=== RAW INFO ===")
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("\nDtypes:\n", df.dtypes)
print("\nNulls before cleaning:\n", df.isna().sum())

#-------- SCHEMA CREATION------------

# ADD SNAKE_CASE TO COLUMNS
df.columns = (
    df.columns
      .str.strip()
      .str.lower()
      .str.replace(' ', '_')
      .str.replace('[^0-9a-zA-Z_]', '', regex=True)
)

print("\n=== After Renaming ===")
print(df.columns.tolist())

# FIX EMPTY SAPCES & MISSING TOKENS
missing_tokens = ["", "NA", "N/A", "na", "Na", "null", "Null", "-", "--"]
df = df.replace(missing_tokens, pd.NA)

# TRIM WHITRSPACES
obj_cols = df.select_dtypes(include="object").columns
df[obj_cols] = df[obj_cols].apply(lambda col: col.str.strip())
print("\nNulls AFTER cleaning tokens:\n", df.isna().sum())

# DATE FORMATTING FIXS & TYPE CASTING
df["trade_date"] = pd.to_datetime(df["trade_date"], format="%m/%d/%Y", errors="coerce")

# CONVERT STRINGS TO REAL NUMBERS
num_cols = ["open_price", "close_price", "volume"]
for col in num_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# STRING TO BOOLEAN CONVERSION
df["validated"] = df["validated"].str.lower()
df["validated"] = df["validated"].map({"yes": True})
df["validated"] = df["validated"].fillna(False)
print("\nDtypes AFTER casting:\n", df.dtypes)

# REMOVE DUPLICATES
before = len(df)
df = df.drop_duplicates()
after = len(df)
print(f"\nDropped {before - after} duplicate rows (if any).")

# ENCAPSULATE CLEANED DATA INTO PARQUET FOLLOWING SCHEMA FRAME
output_path = "cleaned.parquet"
df.to_parquet(output_path, index=False)
print(f"\nSaved cleaned data to: {output_path}")

print("\n=== Cleaned preview ===")
print(df.head())

#------PERSONAL NOTES------
# EXTRCT RAW SAMPLE
# SCHEMA (AXIOMS) ABOUT HOW THE DATA SHOULD LOOK LIKE
# CLEANING STEPS = RULES OF INFERENCE
# CLEAN RAW DATA TO CREATE CLEAN TABLE
# ONCE ITS CLEAN ENCAPSUALTE AS PARQUET FILE
# THE PARQUET IS THE THEOREM PRODUCED AFTER APPLYING THE RULES
