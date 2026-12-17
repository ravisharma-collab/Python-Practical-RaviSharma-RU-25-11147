# Name: Ravi SHarma
# Roll Number: RU-25-11147
# Unit: Unit 5
# Question Number: 5.1

from pathlib import Path
import numpy as np
import pandas as pd

base = Path(__file__).parent
df = pd.DataFrame({
    "Order_ID": list(range(1, 16)) + [1, 2],
    "Date": ["2026-02-10"] * 17,
    "Region": ["North", "South", "East", "West"] * 4 + ["North"],
    "Category": ["Tech", "Books", "Home", "Tech"] * 4 + ["Books"],
    "Product": [f"Item_{i}" for i in range(17)],
    "Units_Sold": [2, 3, np.nan, 4, 1, 5, 2, np.nan, 3, 6, 2, 4, 1, 5, 3, 2, 3],
    "Unit_Price": [400.0, 150.0, 250.0, np.nan, 200.0, 350.0, 120.0, 300.0, np.nan, 400.0, 150.0, 500.0, 220.0, 180.0, 260.0, 400.0, 150.0],
})
df.loc[4, "Region"] = np.nan

df = df.drop_duplicates().reset_index(drop=True)
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("loc >= 800:\n", df.loc[df["Total_Sales"] >= 800, ["Order_ID", "Total_Sales"]])
print("iloc[:3, :4]:\n", df.iloc[:3, :4])
print("By Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("By Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print(df.describe())
df.to_csv(base / "sales.csv", index=False)
