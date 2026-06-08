import streamlit as st
import plotly.express as px
from database import load_table

vol = load_table(
    "stock_volatility"
)

st.title("Volatility Analysis")

fig = px.bar(
    vol,
    x="ticker",
    y="volatility"
)

st.plotly_chart(
    fig,
    use_container_width=True
)