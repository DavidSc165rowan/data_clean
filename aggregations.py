import pandas as pd

# LOAD PARQUET CLEANED DATA
df = pd.read_parquet("cleaned.parquet")

print("Cleaned shape:", df.shape)
print("\nDtypes:\n", df.dtypes)

# AVERAGE VALUES AGGREGATIONS OF TRADE DATE AND TICKER
agg1 = (
    df.groupby(["trade_date", "ticker"], as_index=False)
      .agg(avg_close_price=("close_price", "mean"))
)

# SAVE AGGREGATED DATAFRAMES AS PARQUET FILES
agg1.to_parquet("agg1.parquet", index=False)
print("\n=== agg1: daily avg close by ticker ===")
print(agg1.head())

# AVERAGE VOLUME BY SECTOR
agg2 = (
    df.groupby("sector", as_index=False)
      .agg(avg_volume=("volume", "mean"))
)

agg2.to_parquet("agg2.parquet", index=False)
print("\n=== agg2: avg volume by sector ===")
print(agg2.head())

# DAILY RETURN BY TICKER
df_sorted = df.sort_values(["ticker", "trade_date"])
df_sorted["daily_return"] = (
    df_sorted.groupby("ticker")["close_price"].pct_change()
)

agg3 = (
    df_sorted[["trade_date", "ticker", "close_price", "daily_return"]]
    .dropna(subset=["daily_return"]) 
)

agg3.to_parquet("agg3.parquet", index=False)
print("\n=== agg3: daily return by ticker ===")
print(agg3.head())

print("\nSaved: agg1.parquet, agg2.parquet, agg3.parquet")
