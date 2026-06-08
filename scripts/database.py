from sqlalchemy import create_engine

engine = create_engine(
    "mysql+pymysql://root:Interceptor%40650@localhost/stock_analysis"
)

def save_dataframe(df, table_name):

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    print(f"{table_name} saved successfully")