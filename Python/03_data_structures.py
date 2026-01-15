# 03_data_structures.py
# This script covers Python's built-in Data Structures: Lists, Tuples, Sets, and Dictionaries.

# --- 1. Lists ---
# Ordered, mutable (changeable) collection. Allows duplicate members.

print("--- Lists ---")
my_list = ["apple", "banana", "cherry"]
print("Original List:", my_list)

# Accessing items
print("First item:", my_list[0])
print("Last item:", my_list[-1])

# Modifying items
my_list[1] = "blueberry" 
print("Modified List:", my_list)

# Adding items
my_list.append("date") # Adds to the end
my_list.insert(1, "apricot") # Adds at index 1
print("After Adding:", my_list)

# Removing items
my_list.remove("cherry") # Removes specific item
popped_item = my_list.pop() # Removes last item and returns it
print("After Removing:", my_list)
print("Popped item:", popped_item)

# Slicing
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print("Slice [2:5]:", numbers[2:5]) # Index 2 to 4
print("Slice [::2]:", numbers[::2]) # Every second item


# --- 2. Tuples ---
# Ordered, immutable (unchangeable) collection. Allows duplicate members.
# Faster than lists.

print("\n--- Tuples ---")
my_tuple = ("apple", "banana", "cherry")
print("Tuple:", my_tuple)

# Accessing items (same as lists)
print("Second item:", my_tuple[1])

# Cannot modify: my_tuple[0] = "pear" # This would raise an error!

# Unpacking
(fruit1, fruit2, fruit3) = my_tuple
print(f"Unpacked: {fruit1}, {fruit2}, {fruit3}")


# --- 3. Sets ---
# Unordered, unindexed collection. No duplicate members.

print("\n--- Sets ---")
my_set = {"apple", "banana", "cherry", "apple"} # Duplicate "apple" is ignored
print("Set:", my_set)

# Adding items
my_set.add("date")
print("After Add:", my_set)

# Removing items
my_set.remove("banana")
print("After Remove:", my_set)

# Set Operations
set_a = {1, 2, 3}
set_b = {3, 4, 5}
print("Union:", set_a.union(set_b)) # Combine both
print("Intersection:", set_a.intersection(set_b)) # Common items


# --- 4. Dictionaries ---
# Ordered (since Py 3.7), mutable collection. Stores data in key:value pairs.
# Keys must be unique and immutable.

print("\n--- Dictionaries ---")
student = {
    "name": "John",
    "age": 21,
    "courses": ["Math", "CompSci"]
}
print("Dictionary:", student)

# Accessing values
print("Name:", student["name"])
print("Courses:", student.get("courses"))

# Modifying/Adding values
student["age"] = 22 # Update
student["phone"] = "555-0199" # Add new key-value pair
print("Updated Dict:", student)

# Removing key-value pair
del student["courses"]
print("After deletion:", student)

# Looping through dictionary
print("Keys & Values:")
for key, value in student.items():
    print(f"{key}: {value}")
