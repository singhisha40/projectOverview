import sqlite3
from pathlib import Path

import pandas as pd

root = Path(__file__).resolve().parents[1]
sales = pd.read_csv(root / "data" / "sales_data.csv")

with sqlite3.connect(root / "data" / "sales.db") as connection:
    sales.to_sql("sales", connection, if_exists="replace", index=False)

print(f"Loaded {len(sales)} rows into data/sales.db")
