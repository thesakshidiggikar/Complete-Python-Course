# 06_file_handling_exceptions.py
# This script covers File Handling (Read/Write) and Exception Handling (Try/Except).

import os

# --- 1. File Handling ---
# 'w' - Write (Overwrites existing content, creates if not exists)
# 'a' - Append (Adds to the end of the file)
# 'r' - Read (Default mode)
# 'x' - Create (Creates specified file, returns error if exists)

filename = "example_text_file.txt"

print("--- Writing to File ---")
# Using 'with' statement automatically closes the file after the block
with open(filename, "w") as file:
    file.write("Hello, World!\n")
    file.write("This is a Python course.\n")
    file.write("File handling is easy.\n")
print(f"Written to {filename}")

print("\n--- Reading from File ---")
if os.path.exists(filename):
    with open(filename, "r") as file:
        content = file.read()
        print("File Content:")
        print(content)
else:
    print("File does not exist.")

print("--- Appending to File ---")
with open(filename, "a") as file:
    file.write("Appending a new line.\n")

# Reading line by line
with open(filename, "r") as file:
    print("Reading Lines:")
    for line in file:
        print(line.strip()) # strip() removes newline characters at the end


# --- 2. Exception Handling ---
# Used to handle errors gracefully so the program doesn't crash.

print("\n--- Exception Handling ---")

try:
    # Code that might raise an exception
    numerator = 10
    denominator = 0 # Try changing this to 2
    result = numerator / denominator
    print(f"Result: {result}")

except ZeroDivisionError:
    # Code to run if ZeroDivisionError occurs
    print("Error: Cannot divide by zero!")

except Exception as e:
    # Code to run for any other exception
    print(f"An error occurred: {e}")

finally:
    # Code that always runs, regardless of errors
    print("Execution complete (Finally block).")


# Combining File and Exception Handling
print("\n--- Safe File Reading ---")
try:
    with open("non_existent_file.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("Error: The file you are looking for does not exist.")
