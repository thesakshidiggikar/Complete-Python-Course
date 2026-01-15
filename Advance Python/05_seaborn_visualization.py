# 05_seaborn_visualization.py
# This script covers Seaborn, a statistical data visualization library based on matplotlib.
# NOTE: You need to install seaborn: pip install seaborn

import seaborn as sns
import matplotlib.pyplot as plt

# Seaborn comes with built-in datasets for practice.
print("Loading 'tips' dataset...")
df = sns.load_dataset('tips')
print(df.head())


# --- 1. Distribution Plot (Histogram) ---
print("\nGenerating Distribution Plot...")
plt.figure(figsize=(8, 5))
sns.histplot(df['total_bill'], kde=True, color='purple') # kde=True adds density line

plt.title("Total Bill Distribution")
plt.show()


# --- 2. Box Plot ---
# Useful for visualizing summary statistics and outliers.
print("Generating Box Plot...")
plt.figure(figsize=(8, 5))
sns.boxplot(x='day', y='total_bill', data=df, palette='coolwarm')

plt.title("Total Bill by Day")
plt.show()


# --- 3. Pair Plot ---
# Plots pairwise relationships in a dataset.
print("Generating Pair Plot...")
sns.pairplot(df, hue='sex', palette='husl')
plt.show()


# --- 4. Heatmap (Correlation) ---
# Useful for seeing correlation between numerical variables.

print("Generating Heatmap...")
# Calculate correlation matrix only for numeric columns
corr_matrix = df.select_dtypes(include=['float64', 'int64']).corr()

plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm') # annot=True shows numbers

plt.title("Correlation Heatmap")
plt.show()
