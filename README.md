# Data Cleaning & Viz

This project loads a stock market CSV from URL, cleans and normalizes the data, creates a few small aggregations, and then displays them in an interactive Streamlit dashboard with filters.

---

## 1. Raw Data & Cleaning

- Loaded the raw `stock_market.csv` file with Pandas from URL: "https://raw.githubusercontent.com/gchandra10/filestorage/refs/heads/main/stock_market.csv"
- Inspected:
  - `df.shape`
  - `df.head()`
  - `df.dtypes`
  - `df.isna().sum()`
- Define Schema:
  - Converted column names to `snake_case`.
  - Trimmed whitespace from string columns.
  - Mapped missing tokens like `""`, `NA`, `N/A`, `null`, `-`, `--` to `pd.NA`.
- Target schema:
  - Parsed `trade_date` into a proper datetime (shown as `yyyy-MM-dd`).
  - Converted numeric columns (e.g., `open_price`, `close_price`, `volume`) to numbers.
  - Converted `validated` to a boolean (`"yes"` → `True`, everything else → `False`).
  - Dropped duplicate rows.
- Saved the cleaned dataset as:

`cleaned.parquet`

---

## 2. Aggregations

From `cleaned.parquet`, I created three small aggregations:

- **agg1.parquet** – Daily average close price by ticker  
  - Grouped by `trade_date` and `ticker`
  - Aggregated `close_price` with `mean` → `avg_close_price`

- **agg2.parquet** – Average volume by sector  
  - Grouped by `sector`
  - Aggregated `volume` with `mean` → `avg_volume`

- **agg3.parquet** – Simple daily return by ticker  
  - Sorted by `ticker` and `trade_date`
  - Used `groupby("ticker")["close_price"].pct_change()` to compute  
    `daily_return = (today_close - yesterday_close) / yesterday_close`
  - Dropped the first row per ticker (no previous day, so return is NaN)

---

## 3. Streamlit Dashboard

**Main file:** `app.py`

The app:

- Loads `cleaned.parquet`, `agg1.parquet`, `agg2.parquet`, `agg3.parquet` with `@st.cache_data` so data is cached in memory.
- Provides sidebar filters:
  - **Date range** (based on min/max `trade_date` in the data)
  - **Ticker** (select a single ticker)
- Applies Boolean masks to filter the aggregations by date range and ticker.
- Displays:
  - Filtered tables and charts.

Run the app with:

```bash
streamlit run app.py
