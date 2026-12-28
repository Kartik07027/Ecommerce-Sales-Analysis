
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 45)
print("E-COMMERCE SALES DATA ANALYSIS")
print("=" * 45)

os.makedirs("visuals", exist_ok=True)

df = pd.read_csv("dataset/sales_data.csv")

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

df["Revenue"] = df["Quantity"] * df["Price"]

total_sales = df["Revenue"].sum()
total_orders = df["Order_ID"].nunique()
total_quantity = df["Quantity"].sum()

print("\n--- SALES SUMMARY ---")
print(f"Total Revenue: Rs. {total_sales:,.2f}")
print(f"Total Orders: {total_orders}")
print(f"Total Products Sold: {total_quantity}")

category_sales = df.groupby("Category")["Revenue"].sum()
product_sales = df.groupby("Product")["Revenue"].sum()
city_sales = df.groupby("City")["Revenue"].sum()

df["Month"] = df["Date"].dt.to_period("M").astype(str)
monthly_sales = df.groupby("Month")["Revenue"].sum()

print("\n--- CATEGORY-WISE SALES ---")
print(category_sales)

print("\n--- PRODUCT-WISE SALES ---")
print(product_sales.sort_values(ascending=False))

print("\n--- CITY-WISE SALES ---")
print(city_sales.sort_values(ascending=False))

print("\n--- MONTHLY SALES ---")
print(monthly_sales)

plt.figure(figsize=(10, 5))
monthly_sales.plot(kind="bar")
plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.tight_layout()
plt.savefig("visuals/monthly_sales.png")
plt.close()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Category-wise Revenue")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visuals/category_sales.png")
plt.close()

plt.figure(figsize=(10, 5))
product_sales.sort_values().plot(kind="barh")
plt.title("Product-wise Revenue")
plt.xlabel("Revenue (Rs.)")
plt.tight_layout()
plt.savefig("visuals/product_sales.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.barplot(x=city_sales.index, y=city_sales.values)
plt.title("City-wise Revenue")
plt.xlabel("City")
plt.ylabel("Revenue (Rs.)")
plt.tight_layout()
plt.savefig("visuals/city_sales.png")
plt.close()

print("\nAnalysis completed successfully!")
print("Charts saved inside the visuals folder.")
