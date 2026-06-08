import streamlit as st
import plotly.express as px
from database import load_table

green = load_table(
    "top_green_stocks"
)

red = load_table(
    "top_red_stocks"
)

st.title("Top Performing Stocks")

fig1 = px.bar(
    green,
    x="ticker",
    y="yearly_return",
    title="Top 10 Green Stocks"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

fig2 = px.bar(
    red,
    x="ticker",
    y="yearly_return",
    title="Top 10 Red Stocks"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)