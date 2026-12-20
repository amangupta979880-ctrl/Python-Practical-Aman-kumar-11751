# Name: Aman kumar
# Roll Number: 11751
# Unit: 5
# Question Number: 5.1

from pathlib import Path
import pandas as pd

folder = Path(__file__).parent
products = [("Books", "Novel", 250), ("Stationery", "Pen", 20),
            ("Books", "Atlas", 400), ("Stationery", "Pencil", 10)]
rows = []
for i, date in enumerate(pd.date_range("2026-01-01", periods=18)):
    category, product, price = products[i % 4]
    rows.append([100+i, date, ["North", "South", "West"][i % 3],
                 category, product, 1+i % 7, price])
sales = pd.DataFrame(rows + rows[:2], columns=[
    "Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"])
sales.loc[4, "Region"] = None
sales.loc[7, "Units_Sold"] = None
sales.to_csv(folder / "orders.csv", index=False)

sales = sales.drop_duplicates().copy()
sales["Region"] = sales["Region"].fillna(sales["Region"].mode()[0])
units = sales["Units_Sold"].fillna(sales["Units_Sold"].median())
sales["Units_Sold"] = units
# Pandas aligns the two Series by their row labels.
sales["Total_Sales"] = units * sales["Unit_Price"]
print(sales.loc[sales["Total_Sales"] >= 500, ["Order_ID", "Total_Sales"]])
print(sales.iloc[:5, :4])
print(sales.describe())
summary = sales.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"])
print(summary)
sales.to_csv(folder / "clean_orders.csv", index=False)
summary.to_csv(folder / "summary.csv")
