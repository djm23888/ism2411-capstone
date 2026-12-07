
# ISM2411 Capstone - Retail Store Sales Analysis
# Author: Derrick McCulley

# Business Questions:
# 1. Which product category makes the most revenue?
# 2. Which region has the highest sales?
# 3. Which months have the highest revenue?

# AI Disclosure:
# AI was used to help with Python syntax and debugging.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. LOAD DATA

df = pd.read_csv("data/capstone_retail.csv")

print("Original dataset:")
print(df.shape)

print("\nFirst five rows:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nBasic statistics:")
print(df.describe())


# Check the column names
print("\nColumn names:")
print(df.columns.tolist())

# Check category values
print("\nProduct categories:")
print(df["Product Category"].value_counts())




# 2. CLEAN THE DATA

# Make column names lowercase and easier to work with
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Check the column names after cleaning
print("\nUpdated column names:")
print(df.columns.tolist())

# Check for duplicate rows
print("\nDuplicate rows:")
print(df.duplicated().sum())





# Fix the order dates
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

# Remove rows that do not have a valid order date
df = df.dropna(subset=["order_date"])

# Fix the prices by removing dollar signs and commas
df["unit_price"] = df["unit_price"].astype(str)
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

# Remove negative prices because this analysis focuses on sales
df = df[df["unit_price"] >= 0]

# Fix missing and impossible quantities
df["quantity_sold"] = pd.to_numeric(df["quantity_sold"], errors="coerce")
df = df[df["quantity_sold"] != 9999]
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].median())

# Fix product category names
df["product_category"] = df["product_category"].str.strip().str.title()

# Fix misspelled categories
df["product_category"] = df["product_category"].replace({
    "Electronix": "Electronics",
    "Furnitu Re": "Furniture"
})

# Fill missing product categories
df["product_category"] = df["product_category"].fillna("Unknown")

# Remove duplicate rows
df = df.drop_duplicates()

# Show the results after cleaning
print("\nCleaned dataset:")
print(df.shape)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nProduct categories after cleaning:")
print(df["product_category"].value_counts())



# 3. CREATE NEW COLUMNS

# Calculate the total revenue for each order
df["revenue"] = df["unit_price"] * df["quantity_sold"]

# Get the month from each order date
df["month"] = df["order_date"].dt.month

# Get the quarter from each order date
df["quarter"] = df["order_date"].dt.quarter

print("\nRevenue information:")
print(df[["unit_price", "quantity_sold", "revenue"]].head())


# 4. SUMMARY OF THE CLEANED DATA

print("\nSummary of cleaned data:")
print(df.describe())

print("\nRevenue by region:")
print(df.groupby("region")["revenue"].sum().sort_values(ascending=False))


# Save the cleaned dataset
df.to_csv("data/clean_data.csv", index=False)

print("\nCleaned data saved successfully!")

# Business Questions:
# 1. Which product category brings in the most money for the store?
# 2. Which region has the highest and lowest sales?
# 3. What months have the highest and lowest sales?



# 5. BUSINESS QUESTION 1

# 5. BUSINESS QUESTION 1

# Find which product category makes the most money
category_sales = df.groupby("product_category")["revenue"].sum()
category_sales = category_sales.sort_values(ascending=False)

print("\nRevenue by Product Category:")
print(category_sales)

plt.figure(figsize=(10, 6))
category_sales.plot(kind="bar")
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/category_revenue.png", dpi=150)
plt.show()
plt.close()


# 6. BUSINESS QUESTION 2

# Find which region makes the most money
region_sales = df.groupby("region")["revenue"].sum()
region_sales = region_sales.sort_values(ascending=False)

print("\nRevenue by Region:")
print(region_sales)

plt.figure(figsize=(10, 6))
region_sales.plot(kind="bar")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/region_revenue.png", dpi=150)
plt.show()
plt.close()


# 7. BUSINESS QUESTION 3

# Find which months have the highest sales
monthly_sales = df.groupby("month")["revenue"].sum()
monthly_sales = monthly_sales.sort_index()

print("\nRevenue by Month:")
print(monthly_sales)

plt.figure(figsize=(10, 6))
monthly_sales.plot(kind="bar")
plt.title("Monthly Sales Revenue")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/monthly_revenue.png", dpi=150)
plt.show()
plt.close()


# 8. SAVE CLEAN DATA

df.to_csv("data/clean_data.csv", index=False)

print("\nAll three charts have been created!")
print("Cleaned data has been saved!")
