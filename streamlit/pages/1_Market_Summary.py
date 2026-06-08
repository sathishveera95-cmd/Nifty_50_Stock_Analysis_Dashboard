import streamlit as st
from database import load_table

summary = load_table("market_summary")

st.title("Market Overview")

col1,col2,col3,col4 = st.columns(4)

col1.metric(
    "Green Stocks",
    int(summary["green_stocks"][0])
)

col2.metric(
    "Red Stocks",
    int(summary["red_stocks"][0])
)

col3.metric(
    "Average Price",
    round(summary["avg_price"][0],2)
)

col4.metric(
    "Average Volume",
    int(summary["avg_volume"][0])
)