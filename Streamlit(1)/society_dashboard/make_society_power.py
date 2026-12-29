import pandas as pd
import numpy as np

np.random.seed(42)

months = pd.date_range(
    start="2024-01-01",
    periods=24,
    freq="MS"
)

blocks = ["A", "B", "C", "D"]

base_units = {
    "A": 1800,
    "B": 2000,
    "C": 2300,
    "D": 2600
}

data = []

for month in months:
    for block in blocks:
        seasonal = 300 if month.month in [4, 5, 6] else 0
        noise = np.random.normal(0, 80)

        units = base_units[block] + seasonal + noise

        data.append({
            "month": month,
            "block": block,
            "units_kwh": round(units, 2),
            "bill_inr": round(units * 7.5, 2)
        })

df = pd.DataFrame(data)

df.to_csv("society_power.csv", index=False)

print("Society power dataset created successfully!")
print(df.head())
print("Dataset shape:", df.shape)