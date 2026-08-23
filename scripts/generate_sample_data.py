from pathlib import Path
import numpy as np, pandas as pd, sqlite3

rng = np.random.default_rng(42)
root = Path(__file__).resolve().parents[1]
data = root / "data"; data.mkdir(exist_ok=True)

dates = pd.date_range("2026-01-01", periods=90, freq="D")
regions = ["North","South","East","West"]
products = ["Laptop","Phone","Tablet","Monitor"]
sales = pd.DataFrame({
    "date": dates,
    "region": rng.choice(regions, len(dates)),
    "product": rng.choice(products, len(dates)),
    "sales": np.maximum(1000, rng.normal(12000, 2200, len(dates))),
    "quantity": rng.integers(20, 180, len(dates)),
})
sales.loc[10, "sales"] = 45000
sales.loc[55, "sales"] = 500
sales.to_csv(data/"sales.csv", index=False)

n=80
hr = pd.DataFrame({
    "employee_id": [f"E{i:03d}" for i in range(1,n+1)],
    "department": rng.choice(["Engineering","HR","Sales","Finance"], n),
    "salary": np.maximum(18000, rng.normal(65000, 15000, n)),
    "performance_score": np.clip(rng.normal(7.2, 1.2, n), 1, 10),
    "joining_date": rng.choice(pd.date_range("2020-01-01","2026-06-01"), n),
    "attrition": rng.choice(["Yes","No"], n, p=[.18,.82]),
})
hr.loc[3,"salary"]=250000
hr.to_csv(data/"hr.csv", index=False)

inventory = pd.DataFrame({
    "date": dates,
    "product": rng.choice(products, len(dates)),
    "category": rng.choice(["Electronics","Accessories","Office"], len(dates)),
    "stock": np.maximum(0, rng.normal(500, 120, len(dates))),
    "reorder_level": rng.integers(100, 300, len(dates)),
    "units_sold": np.maximum(0, rng.normal(180, 45, len(dates))),
})
inventory.loc[22,"stock"]=20
inventory.to_csv(data/"inventory.csv", index=False)

with sqlite3.connect(data/"sample.db") as conn:
    sales.to_sql("sales", conn, if_exists="replace", index=False)
    hr.to_sql("hr", conn, if_exists="replace", index=False)
print("Sample datasets created.")
