from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
ROWS = 12000

products = pd.DataFrame(
    [
        ("Laptop", "Electronics", 52000, 46500, 0.07),
        ("Smartphone", "Electronics", 21000, 17200, 0.12),
        ("Tablet", "Electronics", 18000, 14600, 0.06),
        ("Headphones", "Accessories", 2500, 1350, 0.14),
        ("Keyboard", "Accessories", 1500, 900, 0.11),
        ("Mouse", "Accessories", 800, 430, 0.13),
        ("Office Chair", "Furniture", 7500, 5100, 0.08),
        ("Study Desk", "Furniture", 9800, 7200, 0.06),
        ("Bookshelf", "Furniture", 4200, 3300, 0.03),
        ("Printer", "Office Supplies", 11000, 9400, 0.05),
        ("Notebook Pack", "Office Supplies", 350, 210, 0.11),
        ("Desk Lamp", "Office Supplies", 1200, 720, 0.04),
    ],
    columns=["product", "category", "unit_price", "unit_cost", "weight"],
)

days = pd.date_range("2024-01-01", "2025-12-31")
month_factor = {1: 0.85, 2: 0.80, 3: 0.95, 4: 0.90, 5: 0.92, 6: 0.88,
                7: 0.93, 8: 1.05, 9: 1.10, 10: 1.45, 11: 1.55, 12: 1.20}
day_weight = np.array([month_factor[d.month] * (1.15 if d.year == 2025 else 1.0) for d in days])

order_date = rng.choice(days, size=ROWS, p=day_weight / day_weight.sum())
picked = products.iloc[rng.choice(len(products), size=ROWS, p=products["weight"] / products["weight"].sum())].reset_index(drop=True)
region = rng.choice(["North", "South", "East", "West"], size=ROWS, p=[0.28, 0.31, 0.15, 0.26])

quantity = rng.choice([1, 2, 3, 4, 5], size=ROWS, p=[0.48, 0.25, 0.14, 0.08, 0.05])
quantity = np.where(picked["unit_price"] > 15000, np.minimum(quantity, 2), quantity)

discount = rng.choice([0.0, 0.05, 0.10, 0.15], size=ROWS, p=[0.45, 0.30, 0.18, 0.07])
extra = (region == "East") & (rng.random(ROWS) < 0.35)
discount = np.where(extra, np.minimum(discount + 0.05, 0.15), discount)

sales = pd.DataFrame(
    {
        "order_date": pd.to_datetime(order_date),
        "region": region,
        "product": picked["product"],
        "category": picked["category"],
        "quantity": quantity,
        "unit_price": picked["unit_price"],
        "unit_cost": picked["unit_cost"],
        "discount": discount.round(2),
    }
).sort_values("order_date").reset_index(drop=True)

sales.insert(0, "order_id", [f"ORD{n:05d}" for n in range(1, ROWS + 1)])
sales["revenue"] = (sales["quantity"] * sales["unit_price"] * (1 - sales["discount"])).round(2)
sales["cost"] = sales["quantity"] * sales["unit_cost"]
sales["profit"] = (sales["revenue"] - sales["cost"]).round(2)

output = Path(__file__).resolve().parents[1] / "data" / "sales_data.csv"
sales.to_csv(output, index=False, date_format="%Y-%m-%d")
print(f"Saved {len(sales)} rows to {output}")
