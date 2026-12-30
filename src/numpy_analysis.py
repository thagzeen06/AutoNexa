import pandas as pd
import numpy as np

# 1. Load the cleaned dataset
df = pd.read_csv(r"C:\Data Analyist\Car Sales Intelligence & Analytics\data\processed\car_sales_cleaned.csv")

# 2. Convert key numeric columns into NumPy arrays
units_arr = df['Units_Sold'].to_numpy()
price_arr = df['Selling_Price'].to_numpy()
cost_arr = df['Purchase_Cost'].to_numpy()
sales_arr = df['Total_Sales'].to_numpy()
purchase_arr = df['Total_Purchase'].to_numpy()
profit_arr = df['Gross_Profit'].to_numpy()
margin_arr = df['Profit_Margin_Pct'].to_numpy()

# 3. Core Business KPIs
print("=== BUSINESS METRICS ===")
print("Total Units Sold:", np.sum(units_arr))
print("Total Revenue:", np.sum(sales_arr))
print("Total Purchase Cost:", np.sum(purchase_arr))
print("Total Gross Profit:", np.sum(profit_arr))
print("Overall Profit Margin (%):", round((np.sum(profit_arr) / np.sum(sales_arr)) * 100, 2))

# 4. Selling Price Distribution (Statistical Analysis)
print("\n=== SELLING PRICE STATS ===")
print("Mean Selling Price:", round(np.mean(price_arr), 2))
print("Median Selling Price:", round(np.median(price_arr), 2))
print("Std Dev:", round(np.std(price_arr), 2))
print("Min Price:", np.min(price_arr))
print("Max Price:", np.max(price_arr))
print("90th Percentile:", np.percentile(price_arr, 90))

# 5. Conditional Labeling with np.where()
df['Margin_Tier'] = np.where(margin_arr >= 15, 'High Margin (>=15%)', 'Standard Margin (<15%)')
print("\n=== MARGIN TIERS ===")
print(df['Margin_Tier'].value_counts())