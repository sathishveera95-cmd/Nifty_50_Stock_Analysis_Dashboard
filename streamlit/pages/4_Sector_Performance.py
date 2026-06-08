import streamlit as st
import plotly.express as px
from database import load_table

sector = load_table(
    "sector_performance"
)

st.title(
    "Sector Performance"
)

fig = px.bar(
    sector,
    x="sector",
    y="yearly_return"
)

st.plotly_chart(
    fig,
    use_container_width=True
)