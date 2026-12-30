import pandas as pd

df=pd.read_csv(r"C:\Data Analyist\Car Sales Intelligence & Analytics\data\raw\car_sales_raw_dataset.csv")

print(df.head())

print("\n--- SHAPE ---")
print(df.shape)

print("\n--- COLUMNS ---")
print(df.columns)

print("\n--- INFO ---")
print(df.info())

print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

print("\n--- UNIQUE VALUES PER COLUMN ---")
print(df.nunique())