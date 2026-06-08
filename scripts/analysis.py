import pandas as pd

import matplotlib.pyplot as plt

import seaborn as sns

from database import save_dataframe

#Data Cleaning and Analysis

df = pd.read_csv("data/master_stock_data.csv")

df.columns = df.columns.str.lower()

df["date"] = pd.to_datetime(df["date"])

df = df.sort_values(["ticker","date"])

df = df.drop_duplicates()

#print(df.info())

#print(df.isnull().sum())

#Data cleaning on Sector mapping csv file:

sector_df = pd.read_csv("data/sector_mapping.csv")



sector_df.columns = (
    sector_df.columns
             .str.strip()
             .str.lower()
)

print(sector_df.head())

print(sector_df.info())
print(sector_df.shape)

sector_df["symbol"] = (
    sector_df["symbol"]
             .str.strip()
             .str.upper()
)

sector_df["sector"] = (
    sector_df["sector"]
             .str.strip()
)

print(sector_df.isnull().sum())

sector_df = sector_df.dropna()

duplicates = sector_df[
    sector_df.duplicated(
        subset="symbol",
        keep=False
    )
]

print(duplicates)

sector_df = sector_df.drop_duplicates(
    subset="symbol"
)

sector_df["symbol"] = (
    sector_df["symbol"]
             .str.split(":")
             .str[-1]
             .str.strip()
             .str.upper()
)

stock_tickers = set(df["ticker"].unique())

sector_tickers = set(
    sector_df["symbol"].unique()
)


missing = stock_tickers - sector_tickers

print(missing)

sector_df["sector"] = (
    sector_df["sector"]
    .replace({
        "Information Technology":"IT",
        "IT Sector":"IT",
        "Bank":"Banking",
        "Financial":"Financials"
    })
)

print(
    sorted(
        sector_df["sector"].unique()
    )
)

sector_df.to_csv(
    "data/sector_mapping_clean.csv",
    index=False
)



#Python DataFrame for Key Metrics:

#Top 10 Green Stocks:

returns = []

for ticker in df["ticker"].unique():

    stock = df[df["ticker"] == ticker]

    first_close = stock.iloc[0]["close"]
    last_close = stock.iloc[-1]["close"]

    yearly_return = (
        (last_close - first_close)
        / first_close
    ) * 100

    returns.append(
        [ticker, yearly_return]
    )

returns_df = pd.DataFrame(
    returns,
    columns=["ticker","yearly_return"]
)

merged = returns_df.merge(
    sector_df[["symbol","sector"]],
    left_on="ticker",
    right_on="symbol",
    how="left"
)

print(
    merged["sector"]
    .isnull()
    .sum()
)

top_green = (
    returns_df
    .sort_values(
        "yearly_return",
        ascending=False
    )
    .head(10)
)

print(top_green)

#Top 10 Loss Stocks: 

top_red = (
    returns_df
    .sort_values(
        "yearly_return"
    )
    .head(10)
)

print(top_red)

#Market Summary:

green_count = (
    returns_df["yearly_return"] > 0
).sum()

red_count = (
    returns_df["yearly_return"] < 0
).sum()

avg_price = df["close"].mean()

avg_volume = df["volume"].mean()

market_summary = pd.DataFrame({
    "green_stocks":[green_count],
    "red_stocks":[red_count],
    "avg_price":[avg_price],
    "avg_volume":[avg_volume]
})

print(market_summary)

#Volatility Analysis

df["daily_return"] = (
    df.groupby("ticker")["close"]
      .pct_change()
)

volatility_df = (
    df.groupby("ticker")["daily_return"]
      .std()
      .reset_index()
)

volatility_df.columns = [
    "ticker",
    "volatility"
]

top_10_volatile = (
    volatility_df
    .sort_values(
        "volatility",
        ascending=False
    )
    .head(10)
)

print(top_10_volatile)

#Volatility visualization:


plt.figure(figsize=(10,6))

plt.bar(
    top_10_volatile["ticker"],
    top_10_volatile["volatility"]
)

plt.title("Top 10 Most Volatile Stocks")
plt.xlabel("Ticker")
plt.ylabel("Volatility")
plt.xticks(rotation=45)

plt.show()

#Cumulative Return Over Time

df["daily_return"] = (
    df.groupby("ticker")["close"]
      .pct_change()
)

df["cumulative_return"] = (
    1 + df["daily_return"]
).groupby(df["ticker"]).cumprod() - 1

#Top 5 Cumulative Return Stocks

latest_return = (
    df.groupby("ticker")
      ["cumulative_return"]
      .last()
      .reset_index()
)

top5 = (
    latest_return
    .sort_values(
        "cumulative_return",
        ascending=False
    )
    .head(5)
)
print(top5)

#Cumulative Return Visualization

top5_tickers = top5["ticker"].tolist()

for ticker in top5_tickers:

    stock = df[
        df["ticker"] == ticker
    ]

    plt.plot(
        stock["date"],
        stock["cumulative_return"],
        label=ticker
    )

plt.legend()
plt.title("Top 5 Cumulative Returns")
plt.xlabel("Date")
plt.ylabel("Return")
plt.show()

#Sector-wise Performance

returns = []

for ticker in df["ticker"].unique():

    stock = df[df["ticker"] == ticker]

    first_close = stock.iloc[0]["close"]
    last_close = stock.iloc[-1]["close"]

    yearly_return = (
        (last_close - first_close)
        / first_close
    ) * 100

    returns.append(
        [ticker, yearly_return]
    )

returns_df = pd.DataFrame(
    returns,
    columns=[
        "ticker",
        "yearly_return"
    ]
)

sector_performance = (
    merged.groupby("sector")
          ["yearly_return"]
          .mean()
          .reset_index()
)

print(sector_performance)

#Sector Performance Visualization

plt.figure(figsize=(15,8))

plt.bar(
    sector_performance["sector"],
    sector_performance["yearly_return"]
)

plt.title("Average Yearly Return By Sector")
plt.xlabel("Sector")
plt.ylabel("Return %")

plt.xticks(rotation=45 , ha="right")

plt.show()

#Stock Price Correlation

pivot_df = df.pivot(
    index="date",
    columns="ticker",
    values="close"
)

correlation_matrix = (
    pivot_df.corr()
)

correlation_matrix.index.name = "stock1"
correlation_matrix.columns.name = "stock2"


corr_long = (
    correlation_matrix
    .stack()
    .rename("correlation")
    .reset_index()
)

corr_long.columns = [
    "stock1",
    "stock2",
    "correlation"
]

corr_long_pair = corr_long[corr_long["stock1"] != corr_long["stock2"]]

corr_long_pair ["pair"] = corr_long_pair.apply(
    lambda row: tuple(sorted([row["stock1"], row["stock2"]])) ,
    axis=1
)

corr_long_pair = corr_long_pair.drop_duplicates(subset="pair").drop(columns="pair")

corr_long_pair.columns = [
    "stock1",
    "stock2",
    "correlation"
]

print(corr_long_pair.head())

#Top 10 Most Correlated Pairs

top_corr = (
    corr_long_pair
    .sort_values(
        "correlation",
        ascending=False
    )
    .head(10)
)
print(top_corr) 

#Correlation Heatmap visualization


plt.figure(figsize=(14,10))

sns.heatmap(
    correlation_matrix,
    annot=False
)

plt.title(
    "Stock Correlation Heatmap"
)

plt.show()

#top 10 most correlated pairs visualization
plt.figure(figsize=(12,6))  
sns.barplot(
    data=top_corr,
    x="stock1",
    y="correlation",
    hue="stock2"
)   
plt.title("Top 10 Most Correlated Stock Pairs")
plt.xlabel("Stock 1")   
plt.ylabel("Correlation Coefficient")
plt.xticks(rotation=45)
plt.legend(title="Stock 2", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()

#Top 5 Gainers & Losers (Month-wise)

df["month"] = (
    pd.to_datetime(df["date"])
      .dt.to_period("M")
)

monthly_returns = []

for (month, ticker), group in df.groupby(
    ["month", "ticker"]
):

    first_close = group.iloc[0]["close"]

    last_close = group.iloc[-1]["close"]

    monthly_return = (
        (last_close - first_close)
        / first_close
    ) * 100

    monthly_returns.append(
        [
            month,
            ticker,
            monthly_return
        ]
    )

monthly_df = pd.DataFrame(
    monthly_returns,
    columns=[
        "month",
        "ticker",
        "monthly_return"
    ]
)

results = []

for month in monthly_df["month"].unique():

    temp = monthly_df[
        monthly_df["month"] == month
    ]

    gainers = temp.nlargest(
        5,
        "monthly_return"
    )

    losers = temp.nsmallest(
        5,
        "monthly_return"
    )

    gainers["type"] = "Gainer"
    losers["type"] = "Loser"

    results.append(gainers)
    results.append(losers)

monthly_top = pd.concat(results)

print(monthly_top.head(20))

#Monthly Gainers & Losers Visualization

for month in monthly_top["month"].unique():

    temp = monthly_top[
        monthly_top["month"] == month
    ]

    plt.figure(figsize=(8,5))

    plt.bar(
        temp["ticker"],
        temp["monthly_return"]
    )

    plt.title(
        f"{month} Top Gainers & Losers"
    )

    plt.xticks(rotation=45)

    plt.show()

#save_dataframe for analysis results:

save_dataframe(top_green,"top_green_stocks")

save_dataframe(top_red,"top_red_stocks")

save_dataframe(
    market_summary,
    "market_summary"
)

save_dataframe(
    top_10_volatile,
    "stock_volatility"
)

save_dataframe(
    top5,
    "top5_cumulative_return"
)

save_dataframe(
    sector_performance,
    "sector_performance"
)

save_dataframe(
    corr_long,
    "stock_correlation"
)

save_dataframe(
    top_corr,
    "top_10_correlated_pairs"
)

save_dataframe(
    monthly_top,
    "monthly_gainers_losers"
)