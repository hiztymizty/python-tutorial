# ============================================
# Level 6 - Lesson 2: Classes and Objects
# ============================================
# Real-life analogy: When a baby is born, you fill out a birth
# certificate -- name, date of birth, weight, length. The
# FORM is the class. The FILLED-OUT CERTIFICATE is the object.
# __init__ is the moment you fill in the blanks.
#
# "self" is like saying "my" -- when the dog says self.name,
# it means "MY name." Each dog knows its OWN name.
#
# What you'll learn:
# - The class keyword
# - __init__ -- the constructor (runs when you create an object)
# - self -- how an object refers to itself
# - Creating objects (instances)
# - Multiple objects from one class
# - Accessing attributes with dot notation
# ============================================


# --- THE CODE ---

# ---- The simplest possible class ----
print("=== SIMPLEST CLASS ===")
print()

class Cat:
    pass    # "pass" means "nothing here yet" -- an empty class

whiskers = Cat()        # Create an object from the Cat class
print(whiskers)         # <__main__.Cat object at 0x...>
print(type(whiskers))   # <class '__main__.Cat'>

# "whiskers" is an OBJECT (also called an INSTANCE) of the Cat class.
# The class is the blueprint. whiskers is the actual cat.


# ---- The __init__ method (the constructor) ----
print()
print("=== THE __init__ METHOD ===")
print()

# __init__ runs AUTOMATICALLY every time you create a new object.
# Think of it as the "birth certificate" -- it sets up the object
# with its starting data.

class Dog:
    def __init__(self, name, breed, age):
        # "self" refers to the specific object being created.
        # self.name means "THIS dog's name"
        self.name = name
        self.breed = breed
        self.age = age
        print(f"  A new dog was born: {self.name}!")

# When you write Dog("Buddy", "Lab", 3), Python does this:
# 1. Creates a new, empty Dog object
# 2. Calls __init__(that_new_object, "Buddy", "Lab", 3)
# 3. "self" IS that new object -- so self.name = "Buddy" stores the name
# 4. Returns the finished object

print("Creating dogs:")
buddy = Dog("Buddy", "Labrador", 3)
luna = Dog("Luna", "Husky", 2)
max_dog = Dog("Max", "Beagle", 5)


# ---- Accessing attributes with dot notation ----
print()
print("=== ACCESSING ATTRIBUTES ===")
print()

# Use object.attribute to read (or change) an object's data.
print(f"Name: {buddy.name}")
print(f"Breed: {buddy.breed}")
print(f"Age: {buddy.age}")

print()
print(f"Name: {luna.name}")
print(f"Breed: {luna.breed}")
print(f"Age: {luna.age}")

# Each object has its OWN copy of the attributes.
# Changing buddy's name does NOT change luna's name.
print()
print("--- Changing an attribute ---")
buddy.age = 4   # Happy birthday, Buddy!
print(f"Buddy's new age: {buddy.age}")
print(f"Luna's age (unchanged): {luna.age}")


# ---- self explained ----
print()
print("=== UNDERSTANDING self ===")
print()

# "self" is how an object refers to ITSELF.
# It's like the word "my" in English.
#
# When buddy.bark() runs, Python secretly passes buddy as "self".
# So self.name inside bark() becomes buddy.name, which is "Buddy".
#
# When luna.bark() runs, self becomes luna.
# So self.name becomes "Luna".

class Pet:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def introduce(self):
        # "self" here is whichever Pet object calls this method
        print(f"Hi! My name is {self.name} and I'm a {self.species}.")

    def rename(self, new_name):
        old_name = self.name
        self.name = new_name
        print(f"{old_name} is now called {self.name}!")

nemo = Pet("Nemo", "fish")
garfield = Pet("Garfield", "cat")

nemo.introduce()       # self = nemo, so self.name = "Nemo"
garfield.introduce()   # self = garfield, so self.name = "Garfield"

garfield.rename("Garf")
garfield.introduce()   # Now self.name is "Garf"


# ---- Multiple objects from one class ----
print()
print("=== MULTIPLE OBJECTS, ONE CLASS ===")
print()

class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def describe(self):
        return f"{self.name} is in grade {self.grade}."

# Create many students from the same blueprint
students = [
    Student("Alice", 10),
    Student("Bob", 11),
    Student("Charlie", 10),
    Student("Diana", 12),
]

for student in students:
    print(student.describe())

# All four are Student objects, but each has unique data.
# The class is ONE blueprint. The objects are MANY instances.


# ---- Adding attributes later ----
print()
print("=== ADDING ATTRIBUTES AFTER CREATION ===")
print()

# You CAN add attributes to an object after it's created.
# This is valid Python, but not always recommended.

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

my_book = Book("1984", "George Orwell")
print(f"Title: {my_book.title}")
print(f"Author: {my_book.author}")

# Adding a new attribute that wasn't in __init__
my_book.rating = 5
print(f"Rating: {my_book.rating}")

# But be careful: OTHER Book objects won't have .rating
another_book = Book("Dune", "Frank Herbert")
# print(another_book.rating)  # This would cause an AttributeError!
print("another_book does NOT have a .rating attribute (we didn't set one).")


# ---- A more complete example ----
print()
print("=== PUTTING IT ALL TOGETHER ===")
print()

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance    # Default balance is 0

    def deposit(self, amount):
        self.balance += amount
        print(f"  Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"  Cannot withdraw ${amount:.2f}. Balance is only ${self.balance:.2f}.")
        else:
            self.balance -= amount
            print(f"  Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")

    def check_balance(self):
        print(f"  {self.owner}'s balance: ${self.balance:.2f}")

# Create accounts
alice_account = BankAccount("Alice", 1000)
bob_account = BankAccount("Bob")  # Uses default balance of 0

alice_account.check_balance()
bob_account.check_balance()

print()
alice_account.deposit(500)
alice_account.withdraw(200)
alice_account.check_balance()

print()
bob_account.deposit(100)
bob_account.withdraw(150)  # Not enough money!
bob_account.check_balance()


# --- WHAT JUST HAPPENED? ---
#
# 1. We used the "class" keyword to define a blueprint.
#    class Dog: creates a new type of object called Dog.
#
# 2. __init__ is the CONSTRUCTOR -- it runs automatically when
#    you create a new object. It sets up the starting data.
#    Dog("Buddy", "Lab", 3) triggers __init__ with those values.
#
# 3. "self" refers to the SPECIFIC object being worked on.
#    When buddy.introduce() runs, self IS buddy.
#    When luna.introduce() runs, self IS luna.
#    Think of "self" as meaning "me" or "my."
#
# 4. Dot notation (object.attribute) accesses an object's data.
#    buddy.name gives you "Buddy". luna.name gives you "Luna".
#
# 5. Each object is independent. Changing buddy's age doesn't
#    affect luna's age. They are separate houses built from the
#    same blueprint.
#
# 6. You can have methods that MODIFY the object's data, like
#    deposit() and withdraw() changing the balance.


# --- KEY TAKEAWAYS ---
#
# 1. class ClassName: defines a new blueprint for objects.
#    Convention: class names use CamelCase (Dog, BankAccount).
#
# 2. __init__(self, ...) is the constructor. It runs once when
#    the object is created. Use it to set up initial attributes.
#
# 3. "self" is ALWAYS the first parameter of methods inside a class.
#    Python passes it automatically -- you never write self yourself
#    when CALLING a method.
#
# 4. self.attribute_name = value creates an attribute on the object.
#    Access it later with object.attribute_name.
#
# 5. One class, many objects. Each object has its own data.
#
# 6. Methods are functions defined inside a class. They use "self"
#    to access and modify the object's data.


# --- TRY IT YOURSELF ---
#
# 1. Create a class called "Song" with:
#    - __init__ that takes title, artist, and duration_seconds
#    - A method called play() that prints "Now playing: [title] by [artist]"
#    Create 3 songs and call play() on each.
#
# 2. Create a class called "Counter" with:
#    - __init__ that starts the count at 0
#    - A method increment() that adds 1 to the count
#    - A method decrement() that subtracts 1 from the count
#    - A method get_count() that prints the current count
#    Use it: increment 5 times, decrement 2 times, print the count.
#
# 3. Create a class called "Rectangle" with:
#    - __init__ that takes width and height
#    - A method area() that returns width * height
#    - A method perimeter() that returns 2 * (width + height)
#    Create two rectangles and print their areas and perimeters.
#
# 4. In the BankAccount example, what happens if you try to
#    withdraw more than the balance? Why is that check important?
