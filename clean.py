import pandas as pd

# Exercise 1:
df = pd.read_csv("data/messy_sales.csv")

print("Data information:")
df.info()

print("Missing values:")
print(df.isnull().sum())

# Data quality issues:
# Customer ID has 362 missing values.
# Quantity Sold has 94 missing values.
# Unit Price is stored as a string but should be a float.
# Order Date is stored as a string but should be datetime.
# Order ID has 31 missing values.

# Exercise 2:
df.columns = df.columns.str.lower().str.replace(" ", "_")

print("Updated column names:")
print(df.columns.tolist())