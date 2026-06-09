import pandas as pd
from sqlalchemy import create_engine

# Read CSV
df = pd.read_csv("dh_articles.csv")

print(f"Rows found: {len(df)}")

# SQL Server connection
engine = create_engine(
    "mssql+pyodbc://localhost\\SQLEXPRESS01/dh_content?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
)

# Insert into SQL table
df.to_sql(
    "articles",
    engine,
    if_exists="append",
    index=False
)

print("Data inserted successfully!")