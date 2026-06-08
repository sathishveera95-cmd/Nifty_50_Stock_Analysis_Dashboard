import streamlit as st

st.set_page_config(
    page_title="Nifty 50 Stock Performance Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Nifty 50 Stock Performance Dashboard")

st.markdown("""
### Project Overview

This dashboard analyzes Nifty 50 stock performance using:

- Top Gainers & Losers
- Volatility Analysis
- Cumulative Returns
- Sector Performance
- Correlation Analysis
- Monthly Trends

### Technologies Used

- Python
- Pandas
- MySQL
- Streamlit
- Plotly
- YAML Data Processing
""")

st.sidebar.success("Select a page above.")