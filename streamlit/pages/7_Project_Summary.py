import streamlit as st
from database import load_table

green = load_table(
    "top_green_stocks"
)
volatility = load_table(
    "stock_volatility"
)   
sector = load_table(
    "sector_performance"
)   

best_stock = green.sort_values("yearly_return",ascending=False).iloc[0]["ticker"]
volatile_stock = volatility.sort_values("volatility",ascending=False).iloc[0]["ticker"]
best_sector = sector.sort_values("yearly_return",ascending=False).iloc[0]["sector"]

st.metric("Total Stocks",50)
st.metric("Total Trading Days",250)
st.metric("Best Performing Stock",best_stock)
st.metric("Most Volatile Stock",volatile_stock)
st.metric("Best Sector",best_sector)