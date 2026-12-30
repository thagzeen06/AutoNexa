import pandas as pd

# 1. Load raw data
df = pd.read_csv(r"C:\Data Analyist\Car Sales Intelligence & Analytics\data\raw\car_sales_raw_dataset.csv")

# 2. Create a separate copy for cleaning
df_clean = df.copy()

# 3. Remove exact duplicate rows
df_clean = df_clean.drop_duplicates()

# 4. Handle missing categorical values
df_clean['Fuel_Type'] = df_clean['Fuel_Type'].fillna('Unknown')
df_clean['Transmission'] = df_clean['Transmission'].fillna('Unknown')
df_clean['City'] = df_clean['City'].fillna('Unknown')

# 5. Standardize text (remove spaces + Title Case)
df_clean['Brand'] = df_clean['Brand'].str.strip().str.title()
df_clean['City'] = df_clean['City'].str.strip().str.title()

# 6. Convert Sale_Date to datetime
df_clean['Sale_Date'] = pd.to_datetime(df_clean['Sale_Date'], errors='coerce')

# Quick validation
print("New shape:", df_clean.shape)
print("Remaining nulls:\n", df_clean.isnull().sum())
print("Remaining duplicates:", df_clean.duplicated().sum())

# 7. Create derived business columns
df_clean['Total_Sales'] = df_clean['Units_Sold'] * df_clean['Selling_Price']
df_clean['Total_Purchase'] = df_clean['Units_Sold'] * df_clean['Purchase_Cost']
df_clean['Gross_Profit'] = df_clean['Total_Sales'] - df_clean['Total_Purchase']
df_clean['Profit_Margin_Pct'] = ((df_clean['Gross_Profit'] / df_clean['Total_Sales']) * 100).round(2)

# 8. Extract date parts for time-based analysis
df_clean['Year'] = df_clean['Sale_Date'].dt.year
df_clean['Month'] = df_clean['Sale_Date'].dt.month
df_clean['Month_Name'] = df_clean['Sale_Date'].dt.month_name()

# 9. Validate final cleaned dataset
print("Final Shape:", df_clean.shape)
print("Total Nulls:", df_clean.isnull().sum().sum())
print("Total Duplicates:", df_clean.duplicated().sum())
print("\nFirst 5 rows of new columns:")
print(df_clean[['Sale_ID', 'Total_Sales', 'Total_Purchase', 'Gross_Profit', 'Profit_Margin_Pct', 'Year', 'Month_Name']].head())

# 10. Export cleaned dataset (make sure data/processed folder exists)
df_clean.to_csv(r"C:\Data Analyist\Car Sales Intelligence & Analytics\data\processed\car_sales_cleaned.csv", index=False)
print("\nSaved cleaned dataset successfully!")