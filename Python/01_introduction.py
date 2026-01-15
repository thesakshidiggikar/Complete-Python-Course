# 01_introduction.py
# This script introduces the basics of Python programming: Variables, Data Types, Type Conversion, Input/Output.

# --- 1. Variables and Data Types ---
# Variables are containers for storing data values.
# In Python, you don't need to declare the variable type explicitly.

# Integer (whole number)
age = 25
print("Age:", age, "| Type:", type(age))

# Float (decimal number)
height = 5.9
print("Height:", height, "| Type:", type(height))

# String (text)
name = "Alice"
print("Name:", name, "| Type:", type(name))

# Boolean (True/False)
is_student = True
print("Is Student:", is_student, "| Type:", type(is_student))


# --- 2. Type Conversion (Casting) ---
# Converting one data type into another.

# String to Integer
num_str = "100"
num_int = int(num_str)
print(f"String '{num_str}' converted to Integer: {num_int}")

# Integer to Float
float_val = float(num_int)
print(f"Integer {num_int} converted to Float: {float_val}")

# Integer to String
str_val = str(age)
print(f"Integer {age} converted to String: '{str_val}'")


# --- 3. Basic Input and Output ---
# input() function takes input from the user (always as a string).
# print() function outputs data to the console.

user_name = input("Enter your name: ")  # Try entering your name
print("Hello, " + user_name + "! Welcome to Python.")

# Taking numeric input need casting
user_age = input("Enter your age: ")
user_age_int = int(user_age) # Convert string input to integer
print(f"Next year, you will be {user_age_int + 1} years old.")


# --- 4. Comments ---
# Single line comments start with #
'''
Multi-line comments can be written 
inside triple quotes like this.
'''
print("End of Introduction script.")
