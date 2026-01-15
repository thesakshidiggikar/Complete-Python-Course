# 04_functions.py
# This script covers Functions: Defining, Calling, Arguments, Return Values, Scope, and Lambda.

# --- 1. Defining and Calling Functions ---
# A function is a block of code which only runs when it is called.

def greet():
    print("Hello from a function!")

print("Calling greet():")
greet()


# --- 2. Arguments and Parameters ---
# Information can be passed into functions as arguments.

def greet_person(name):
    print(f"Hello, {name}!")

print("\nCalling greet_person():")
greet_person("Alice")
greet_person("Bob")

# Default Arguments
def describe_pet(pet_name, animal_type="dog"):
    print(f"I have a {animal_type} named {pet_name}.")

print("\nDefault Arguments:")
describe_pet("Harry")
describe_pet("Whiskers", "cat")


# --- 3. Return Values ---
# To let a function return a value, use the return statement.

def square(number):
    return number * number

result = square(4)
print(f"\nSquare of 4 is: {result}")


# --- 4. Variable Scope ---
# Variables created inside a function are local (only usable inside that function).

global_var = "I am global"

def scope_test():
    local_var = "I am local"
    print(f"Inside function: {global_var} and {local_var}")

scope_test()
# print(local_var) # This would raise an error because local_var is not defined outside


# --- 5. *args and **kwargs ---
# Used for variable number of arguments.

# *args: Receives arguments as a tuple
def sum_all(*args):
    return sum(args)

print(f"\nSum of variables: {sum_all(1, 2, 3, 4, 5)}")

# **kwargs: Receives arguments as a dictionary
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print("Keyword arguments:")
print_info(name="John", age=30, city="New York")


# --- 6. Lambda Functions ---
# Small anonymous functions. Syntax: lambda arguments : expression

add_ten = lambda x: x + 10
print(f"\nLambda add_ten(5): {add_ten(5)}")

multiply = lambda a, b: a * b
print(f"Lambda multiply(5, 6): {multiply(5, 6)}")
