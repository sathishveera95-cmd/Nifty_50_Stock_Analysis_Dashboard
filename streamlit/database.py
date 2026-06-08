from sqlalchemy import create_engine
import pandas as pd
import streamlit as st

engine = create_engine(
    "mysql+pymysql://root:Interceptor%40650@localhost/stock_analysis"
)

@st.cache_data
def load_table(table_name):
    query = f"SELECT * FROM {table_name}"
    return pd.read_sql(query, engine)
