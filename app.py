import pandas as pd
import streamlit as st

# LOAD PARQUET FILES WITH CACHING
@st.cache_data
def load_cleaned():
    return pd.read_parquet("cleaned.parquet")

@st.cache_data
def load_agg1():
    return pd.read_parquet("agg1.parquet")

@st.cache_data
def load_agg2():
    return pd.read_parquet("agg2.parquet")

@st.cache_data
def load_agg3():
    return pd.read_parquet("agg3.parquet")

# MAIN APP (STREAMLIT)
st.title("Data Cleaning & Visualization App")

# LOAD DATA
cleaned = load_cleaned()
agg1 = load_agg1()   
agg2 = load_agg2()   
agg3 = load_agg3()   

# SIEVE FOR FILTERS
st.sidebar.header("Filters")

# TICKER FILTER
all_tickers = sorted(cleaned["ticker"].dropna().unique())
selected_ticker = st.sidebar.selectbox("Select ticker", all_tickers)

# DATE RANGE FILTER 
min_date = cleaned["trade_date"].min().date()
max_date = cleaned["trade_date"].max().date()

date_range = st.sidebar.date_input(
    "Date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

if isinstance(date_range, tuple):
    start_date, end_date = date_range
else:
    start_date = end_date = date_range #error fallback

# FILETERING LOGIC FOR CHARTS
mask_dates = (agg1["trade_date"] >= pd.to_datetime(start_date)) & (
    agg1["trade_date"] <= pd.to_datetime(end_date)
)
agg1_filt = agg1[mask_dates & (agg1["ticker"] == selected_ticker)]

mask_dates_ret = (agg3["trade_date"] >= pd.to_datetime(start_date)) & (
    agg3["trade_date"] <= pd.to_datetime(end_date)
)
agg3_filt = agg3[mask_dates_ret & (agg3["ticker"] == selected_ticker)]

# CHARTS

st.subheader(f"Daily Average Close Price – {selected_ticker}")
st.line_chart(
    agg1_filt.set_index("trade_date")["avg_close_price"]
)

st.subheader("Average Volume by Sector")
st.bar_chart(
    agg2.set_index("sector")["avg_volume"]
)

st.subheader(f"Daily Return – {selected_ticker}")
st.line_chart(
    agg3_filt.set_index("trade_date")["daily_return"]
)
# DATAFRAMES DISPLAY
with st.expander("Show filtered price data"):
    st.dataframe(agg1_filt)

with st.expander("Show daily returns data"):
    st.dataframe(agg3_filt)


#------PERSONAL NOTES------
#LOAD AGGREGATIONS PARQUET FILES
#STREAMLIT CACHING TO AVOID RELOADING EACH TIME (SIMILIAR TO SAVING THE LAST THEOREM INTEA OF RUNNING THE PROOF FROM SCRATCH)
#USER SELECTS DATE RANGE AND TICKER
#CACHED PARQUET FILES ARE DEPENDENT ON DATE RANGE AND TICKER SELECTION
#APPLY FILTER LOGIC TO THE AGGREGATED DATAFRAMES
#DISPLAY CHARTS BASED ON FILTERED DATAFRAMES