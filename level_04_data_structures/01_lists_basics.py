# ============================================
# Level 4 - Lesson 1: Lists Basics
# ============================================
# Real-life analogy: A list is like a row of numbered lockers.
# Each locker has a number (index) and holds one item.
# Locker 0 is the first, locker 1 is the second, and so on.
# You can open any locker, swap out what's inside, or check
# how many lockers there are.
#
# What you'll learn:
# - Creating lists with []
# - Lists can hold any type (strings, numbers, mixed)
# - Accessing items by index (0-based!)
# - Negative indexing ([-1] is the last item)
# - Slicing lists [start:stop:step]
# - len() to get list length
# - Lists are mutable (you can change them)
# ============================================


# --- THE CODE ---

# ---- Creating lists ----
# Use square brackets [] to create a list.

fruits = ["apple", "banana", "cherry", "date", "elderberry"]
print("Fruits:", fruits)

numbers = [10, 20, 30, 40, 50]
print("Numbers:", numbers)

# Lists can hold different types at the same time!
mixed = ["Alice", 25, True, 3.14]
print("Mixed list:", mixed)

# An empty list
empty = []
print("Empty list:", empty)


# ---- Accessing items by index ----
# Think of index as the locker number. The FIRST locker is number 0.
#
#   Index:    0        1        2        3          4
#           "apple" "banana" "cherry" "date" "elderberry"

print("\n--- Accessing items by index ---")
print("First fruit (index 0):", fruits[0])    # apple
print("Second fruit (index 1):", fruits[1])   # banana
print("Third fruit (index 2):", fruits[2])    # cherry


# ---- Negative indexing ----
# Negative numbers count from the END of the list.
# -1 is the last item, -2 is the second-to-last, etc.
#
#   Index:   -5       -4       -3      -2        -1
#           "apple" "banana" "cherry" "date" "elderberry"

print("\n--- Negative indexing ---")
print("Last fruit (index -1):", fruits[-1])          # elderberry
print("Second to last (index -2):", fruits[-2])      # date
print("First fruit (index -5):", fruits[-5])         # apple


# ---- Slicing lists ----
# Slicing lets you grab a PORTION of the list.
# Syntax: list[start:stop:step]
#   start = where to begin (included)
#   stop  = where to end (NOT included!)
#   step  = how many to skip (default is 1)

print("\n--- Slicing ---")
print("fruits[1:3]  =", fruits[1:3])     # ["banana", "cherry"] -- stop is excluded!
print("fruits[:3]   =", fruits[:3])      # ["apple", "banana", "cherry"] -- from the start
print("fruits[2:]   =", fruits[2:])      # ["cherry", "date", "elderberry"] -- to the end
print("fruits[:]    =", fruits[:])       # entire list (a copy)

# Using step
print("fruits[::2]  =", fruits[::2])    # every 2nd item: ["apple", "cherry", "elderberry"]
print("fruits[::-1] =", fruits[::-1])   # reversed list!


# ---- Length of a list ----
print("\n--- Length ---")
print("Number of fruits:", len(fruits))   # 5
print("Number of numbers:", len(numbers)) # 5
print("Empty list length:", len(empty))   # 0


# ---- Lists are mutable (you can change them) ----
# Unlike some other data types, you can change a list after creating it.

print("\n--- Mutability ---")
print("Before:", fruits)

fruits[0] = "avocado"           # Replace the first item
print("After changing index 0:", fruits)

fruits[1] = "blueberry"         # Replace the second item
print("After changing index 1:", fruits)


# You can also replace a slice (multiple items at once)
colors = ["red", "green", "blue", "yellow", "purple"]
print("\nColors before:", colors)

colors[1:3] = ["grey", "black"]  # Replace index 1 and 2
print("Colors after slice replacement:", colors)


# ---- Checking if an item is in a list ----
print("\n--- Membership check ---")
print("Is 'avocado' in fruits?", "avocado" in fruits)     # True
print("Is 'mango' in fruits?", "mango" in fruits)         # False
print("Is 'mango' NOT in fruits?", "mango" not in fruits) # True


# --- WHAT JUST HAPPENED? ---
#
# 1. We created lists using square brackets [].
#    fruits = ["apple", "banana", "cherry", "date", "elderberry"]
#    This creates a list with 5 items, each in its own "locker."
#
# 2. We accessed items by their index number (starting from 0).
#    fruits[0] gives us "apple" -- the first item.
#    Think of it like: "Open locker number 0."
#
# 3. We used negative indexing to count from the end.
#    fruits[-1] gives us "elderberry" -- the last item.
#    This is super handy when you don't know how long the list is!
#
# 4. We sliced the list to get portions.
#    fruits[1:3] gives us items at index 1 and 2 (NOT 3!).
#    The stop index is always EXCLUDED. This is a common gotcha.
#
# 5. We used len() to count items.
#    len(fruits) returns 5.
#
# 6. We changed items inside the list (mutability).
#    fruits[0] = "avocado" replaces the first item.
#    This works because lists are MUTABLE -- they can be changed.
#
# 7. We checked membership with "in".
#    "avocado" in fruits returns True if it's in the list.


# --- KEY TAKEAWAYS ---
#
# 1. Lists are ordered collections created with [].
# 2. Indexing starts at 0, not 1! The first item is list[0].
# 3. Negative indexing: list[-1] is always the last item.
# 4. Slicing: list[start:stop] -- start is included, stop is excluded.
# 5. len(list) tells you how many items are in the list.
# 6. Lists are mutable -- you can change, add, or remove items.
# 7. Use "in" to check if something is in a list.


# --- TRY IT YOURSELF ---
#
# 1. Create a list called "weekdays" with all 5 weekday names.
#    Print the first day and the last day.
#
# 2. Create a list of your 5 favorite movies.
#    Use slicing to print only the middle 3.
#
# 3. Create a list of numbers from 1 to 10.
#    Use slicing with a step to print only the even numbers.
#    Hint: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10][1::2] -- why does this work?
#
# 4. Create a list and reverse it using slicing ([::-1]).
#    Compare the original and the reversed version.
#
# 5. What happens if you try fruits[10]? Try it and read the error message.
#    This is called an "IndexError" -- it means you went out of bounds.
