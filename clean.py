# Self Assessment 1:
# I think filling missing values is the hardest decision.
# I would want to know why the values are missing before filling them.

# Self Assessment 2:
# I think my comments explain why I made each decision.

# Self Assessment 3:
# I was surprised that the maximum quantity was 9999
# when the median was only 3.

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

# Exercise 3:
print("Shape before cleaning:")
print(df.shape)

# I remove these rows because the order ID and date
# are important information about each order.
df = df.dropna(subset=["order_id", "order_date"])

# I use the average because there are not many missing quantities.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# I keep the rows with missing customer IDs and regions
# because these sales still happened.

print("Shape after cleaning:")
print(df.shape)

print("Missing values after cleaning:")
print(df.isnull().sum())

# Exercise 4:
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("Bad dates:")
print(df["order_date"].isnull().sum())

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)
df["unit_price"] = df["unit_price"].astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print("Updated data types:")
print(df.dtypes)

# Exercise 5:
duplicates = df.duplicated().sum()

print("Number of duplicate rows:")
print(duplicates)

if duplicates > 0:
    df = df.drop_duplicates()

print("Shape after removing duplicates:")
print(df.shape)

# Exercise 6:
print("Descriptive statistics:")
print(df.describe())

# The maximum quantity is 9999, which is a data entry error.
# I remove these rows because they are not real orders.

# The minimum revenue is -3268.
# I keep negative revenues because they represent customer returns.

df = df[df["quantity_sold"] != 9999]

print("Shape after removing incorrect quantities:")
print(df.shape)

# Exercise 7:
df.to_csv("data/clean_sales.csv", index=False)

clean_df = pd.read_csv("data/clean_sales.csv")

print("Data types after reloading:")
clean_df.info()

clean_df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print("Data types after parsing dates:")
clean_df.info()