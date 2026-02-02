import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("train.csv")
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

category_sales = df.groupby('category')['sales'].sum().sort_values(ascending=False)

category_sales.plot(kind='bar', figsize=(8,5))
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.savefig("sales_by_category.png")
print("Saved sales_by_category.png")
