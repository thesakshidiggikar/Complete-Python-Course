# 02_pandas_intro.py
# This script covers Pandas, a library for data manipulation and analysis.
# NOTE: You need to install pandas: pip install pandas

import pandas as pd

# --- 1. Series ---
# A one-dimensional labeled array holding data of any type.

print("--- Pandas Series ---")
data = [10, 20, 30, 40]
series = pd.Series(data, index=['a', 'b', 'c', 'd']) # Custom index
print("Series with custom index:")
print(series)
print(f"Accessing 'b': {series['b']}")


# --- 2. DataFrames ---
# A two-dimensional data structure, like a table (rows and columns).

print("\n--- Pandas DataFrame ---")
# Creating DataFrame from Dictionary
data_dict = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 40],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston']
}

df = pd.DataFrame(data_dict)
print("DataFrame:")
print(df)


# --- 3. Inspecting Data ---
# Methods to quickly understand your data.

print("\n--- Inspecting Data ---")
print("Head (First 2 rows):")
print(df.head(2)) # Default is 5

print("\nShape (Rows, Cols):", df.shape)

print("\nInfo (Data types and non-null counts):")
df.info()

print("\nDescribe (Summary statistics for numeric cols):")
print(df.describe())


# --- 4. Accessing Data ---

print("\n--- Accessing Data ---")
# Accessing a Column
print("Ages:\n", df['Age'])

# Accessing Rows (loc and iloc)
# loc refers to label-based indexing
# iloc refers to integer-based indexing

print("\nRow at index 1 (Bob):")
print(df.iloc[1])


# --- 5. Reading Files (Concept) ---
# Pandas can read contents from CSV, Excel, SQL, JSON, etc.
# Example command:
# df = pd.read_csv('filename.csv') 
# df.to_csv('new_filename.csv', index=False)
print("\n(Note: Use pd.read_csv('file.csv') to load real data)")
