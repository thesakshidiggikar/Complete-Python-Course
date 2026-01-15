# 01_numpy_basics.py
# This script covers NumPy, a powerful library for numerical computing.
# NOTE: You need to install numpy first: pip install numpy

import numpy as np

# --- 1. Creating Arrays ---
# NumPy's main object is the homogeneous multidimensional array.

print("--- Creating Arrays ---")
# From a Python list
py_list = [1, 2, 3, 4, 5]
np_arr = np.array(py_list)
print("NumPy Array:", np_arr)
print("Type:", type(np_arr))

# Array with zeros
zeros = np.zeros(5) # 1D array of 5 zeros
print("Zeros:", zeros)

# Array with ones
ones = np.ones((2, 3)) # 2x3 matrix of ones
print("Ones (2x3):\n", ones)

# Range of numbers (arange)
range_arr = np.arange(0, 10, 2) # Start, Stop, Step
print("Range 0-10 step 2:", range_arr)

# Random numbers
random_arr = np.random.rand(3) # 3 random numbers between 0 and 1
print("Random:", random_arr)


# --- 2. Array Attributes ---
# Understanding shape and size.

print("\n--- Attributes ---")
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("Matrix:\n", matrix)
print(f"Shape: {matrix.shape}") # (Rows, Columns)
print(f"Size: {matrix.size}")   # Total elements
print(f"Dimensions: {matrix.ndim}") # Number of dimensions


# --- 3. Indexing and Slicing ---
# Accessing elements.

print("\n--- Indexing & Slicing ---")
arr = np.array([10, 20, 30, 40, 50])

# Access single element
print(f"Element at index 1: {arr[1]}")

# Slicing [start:stop]
print(f"Slice [1:4]: {arr[1:4]}")

# 2D Array Indexing
print(f"Element at [1, 2] of matrix (Row 1, Col 2): {matrix[1, 2]}")


# --- 4. Basic Operations ---
# Element-wise operations.

print("\n--- Operations ---")
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(f"a vector: {a}")
print(f"b vector: {b}")

# Addition
print(f"a + b: {a + b}")

# Multiplication
print(f"a * b: {a * b}")

# Scalar multiplication
print(f"a * 10: {a * 10}")

# Useful methods
print(f"Max of a: {a.max()}")
print(f"Mean of a: {a.mean()}")
print(f"Sum of a: {a.sum()}")
