import pandas as pd
import matplotlib.pyplot as plt

# load data
df = pd.read_csv("train.csv")

# clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# fix date column
df['order_date'] = pd.to_datetime(df['order_date'], dayfirst=True)

# 1. Monthly sales trend
monthly_sales = df.groupby(df['order_date'].dt.to_period('M'))['sales'].sum()
monthly_sales.plot(figsize=(10,5))
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("monthly_sales.png")
plt.clf()

# 2. Sales by region
region_sales = df.groupby('region')['sales'].sum().sort_values(ascending=False)
region_sales.plot(kind='bar', figsize=(8,5))
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.savefig("sales_by_region.png")
plt.clf()

# 3. Sales by category
category_sales = df.groupby('category')['sales'].sum().sort_values(ascending=False)
category_sales.plot(kind='bar', figsize=(8,5))
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.savefig("sales_by_category.png")
plt.clf()

print("All charts generated successfully")
