# 02_control_flow.py
# This script covers Control Flow in Python: Conditional Statements and Loops.

# --- 1. Conditional Statements (if, elif, else) ---
# Used to make decisions in code.

score = 85

print(f"Score: {score}")
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")

# Nested if
num = 10
if num > 0:
    if num % 2 == 0:
        print(f"{num} is a positive even number.")
    else:
        print(f"{num} is a positive odd number.")


# --- 2. Loops ---
# Used to repeat a block of code.

# A) For Loop
# Iterate over a sequence (list, range, string).

print("\n--- For Loop ---")
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")

# Using range()
# range(start, stop, step) - stop is exclusive
print("\nCounting 1 to 5:")
for i in range(1, 6): 
    print(i, end=" ") # end=" " prints on the same line
print() # Newline

# B) While Loop
# Repeat as long as a condition is true.

print("\n--- While Loop ---")
count = 0
while count < 3:
    print(f"Count is {count}")
    count += 1


# --- 3. Break, Continue, Pass ---
# Control loop execution.

print("\n--- Loop Control Statements ---")
for i in range(10):
    if i == 3:
        print("Skipping 3 (Continue)")
        continue # Skip the rest of the code inside loop for this iteration
    if i == 6:
        print("Stopping at 6 (Break)")
        break # Exit the loop completely
    print(i, end=" ")
print()

# Pass is a null operation (placeholder)
def future_function():
    pass # Todo: implement later
