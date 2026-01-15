# 04_matplotlib_basics.py
# This script covers Matplotlib for data visualization.
# NOTE: You need to install matplotlib: pip install matplotlib

import matplotlib.pyplot as plt

# --- 1. Line Plot ---
# Useful for viewing trends over time.

print("Generating Line Plot...")
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.figure(figsize=(8, 5)) # Set graph size
plt.plot(x, y, color='blue', linestyle='--', marker='o') # Line style

plt.title("Simple Line Plot")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.grid(True) # Add grid lines
plt.show() # Display the plot (Pop-up window)


# --- 2. Bar Plot ---
# Useful for comparing categories.

print("Generating Bar Plot...")
categories = ['A', 'B', 'C', 'D']
values = [10, 24, 36, 15]

plt.figure(figsize=(8, 5))
plt.bar(categories, values, color=['red', 'green', 'blue', 'orange'])

plt.title("Category Values")
plt.xlabel("Category")
plt.ylabel("Values")
plt.show()


# --- 3. Scatter Plot ---
# Useful for seeing relationships between two variables.

print("Generating Scatter Plot...")
height = [160, 170, 180, 165, 175]
weight = [60, 70, 80, 65, 72]

plt.figure(figsize=(8, 5))
plt.scatter(height, weight, color='purple', s=100) # s is size of dots

plt.title("Height vs Weight")
plt.xlabel("Height (cm)")
plt.ylabel("Weight (kg)")
plt.show()
