
import pandas as pd

# Load Dataset
df = pd.read_csv("sales_data.csv")

print("\nOriginal Dataset")
print(df)

# Create Total Sales Column
df["Total_Sales"] = df["Price"] * df["Quantity"]

print("\nDataset After Adding Total Sales")
print(df)

# Filter Electronics Products
electronics = df[df["Category"] == "Electronics"]

print("\nElectronics Products")
print(electronics)

# Group By Category
grouped = df.groupby("Category")["Total_Sales"].sum()

print("\nTotal Sales By Category")
print(grouped)

# Insights
highest_sale = df["Total_Sales"].max()

print("\nInsights")
print("Highest Sale Value:", highest_sale)