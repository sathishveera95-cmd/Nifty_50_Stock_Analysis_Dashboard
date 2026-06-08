import streamlit as st
import plotly.express as px
from database import load_table

monthly = load_table(
    "monthly_gainers_losers"
)

st.title(
    "Monthly Gainers & Losers"
)

selected_month = st.selectbox(
    "Select Month",
    sorted(monthly["month"].unique())
)

filtered = monthly[
    monthly["month"] == selected_month
]

fig = px.bar(
    filtered,
    x="ticker",
    y="monthly_return",
    color="type"
)

st.plotly_chart(
    fig,
    use_container_width=True
)