# 03_pandas_manipulation.py
# This script covers Manipulating DataFrames: Filtering, Sorting, Missing Data, and GroupBy.
# NOTE: You need to install pandas: pip install pandas

import pandas as pd
import numpy as np

# Sample Data
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank'],
    'Department': ['HR', 'IT', 'IT', 'HR', 'Finance', 'Finance'],
    'Age': [25, 30, 35, 40, 22, np.nan], # np.nan represents missing data
    'Salary': [50000, 70000, 80000, 60000, 45000, 55000]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)


# --- 1. Selection and Filtering ---
print("\n--- Filtering ---")
# Filter employees in IT department
it_employees = df[df['Department'] == 'IT']
print("IT Employees:\n", it_employees)

# Filter employees older than 30
older_than_30 = df[df['Age'] > 30]
print("\nEmployees > 30:\n", older_than_30)


# --- 2. Sorting ---
print("\n--- Sorting ---")
# Sort by Salary in descending order
sorted_df = df.sort_values(by='Salary', ascending=False)
print("Sorted by Salary (Desc):\n", sorted_df)


# --- 3. Handling Missing Data ---
print("\n--- Missing Data ---")
# checking for null values
print("Values are null:\n", df.isnull())

# A) Drop rows with missing values
df_dropped = df.dropna()
print("\nDropped Rows with NaN:\n", df_dropped)

# B) Fill missing values
# Filling NaN age with the mean age
mean_age = df['Age'].mean()
df_filled = df.copy()
df_filled['Age'] = df_filled['Age'].fillna(mean_age)
print(f"\nFilled NaN Age with Mean ({mean_age}):\n", df_filled)


# --- 4. GroupBy ---
# Group data by categories and apply a function (sum, mean, count).

print("\n--- GroupBy ---")
# Average salary per Department
avg_salary = df.groupby('Department')['Salary'].mean()
print("Average Salary per Department:\n", avg_salary)

# Count of employees in each department
count_employees = df.groupby('Department')['Name'].count()
print("\nNum Employees per Department:\n", count_employees)
