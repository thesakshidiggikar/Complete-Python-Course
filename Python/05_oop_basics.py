# 05_oop_basics.py
# This script covers Object-Oriented Programming (OOP) Basics: Classes, Objects, Methods, and Inheritance.

# --- 1. Classes and Objects ---
# A Class is a blueprint for creating objects (data structures).
# An Object is an instance of a Class.

class Dog:
    # The __init__ method is a special method, called a constructor, 
    # which is called when a new object is created.
    # 'self' represent the instance of the class.
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # A method is a function defined inside a class.
    def bark(self):
        print(f"{self.name} says Woof!")

    def describe(self):
        print(f"{self.name} is {self.age} years old.")

# Creating Objects
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

# Accessing attributes and methods
print(f"Dog 1: {dog1.name}")
dog1.bark()
dog1.describe()

print(f"\nDog 2: {dog2.name}")
dog2.describe()


# --- 2. Inheritance ---
# Inheritance allows us to define a class that inherits all the methods and properties from another class.

# Parent Class
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Some sound")

# Child Class
class Cat(Animal):
    def speak(self):
        print("Meow")

# Child Class overriding the parent method
class Cow(Animal):
    def speak(self):
        print("Moo")

print("\n--- Inheritance ---")
cat = Cat("Whiskers")
cow = Cow("Bessie")

print(f"{cat.name} says:")
cat.speak()

print(f"{cow.name} says:")
cow.speak()


# --- 3. Encapsulation (Brief) ---
# Restricting access to methods and variables.
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance # Private attribute (prefixed with __)

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited {amount}")

    def get_balance(self):
        return self.__balance

print("\n--- Encapsulation ---")
account = BankAccount("Alice", 1000)
account.deposit(500)
# print(account.__balance) # This will raise an error because it's private
print("Balance:", account.get_balance())
