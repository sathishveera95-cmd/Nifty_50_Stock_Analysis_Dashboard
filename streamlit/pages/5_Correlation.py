import streamlit as st
import pandas as pd
import plotly.express as px
from database import load_table

corr = load_table(
    "stock_correlation"
)

pivot = corr.pivot(
    index="stock1",
    columns="stock2",
    values="correlation"
)

fig = px.imshow(
    pivot,
    aspect="auto"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

top_corr = load_table(
    "top_10_correlated_pairs"
)
fig2 = px.scatter(
    top_corr, 
    x="correlation",
    y="stock1", 
    color="stock2",
    title="top_10_correlated_pairs"
)
st.plotly_chart(
    fig2,
    use_container_width=True
)       

