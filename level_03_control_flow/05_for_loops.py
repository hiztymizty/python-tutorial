# ============================================
# Level 3 - Lesson 5: for Loops
# ============================================
# Real-life analogy: An assembly line in a factory.
# A conveyor belt brings one item at a time. A worker does the SAME
# action on EACH item: inspect it, stamp it, box it. One by one,
# every item gets processed. That's a for loop!
#
# What you'll learn:
# - Iterating over a list with for
# - Iterating over a string
# - Using for with range()
# - Loop variable naming conventions
# - Multiple practical examples
# ============================================


# --- THE CODE ---

# ---- Basic for loop: iterating over a list ----
print("--- Looping through a list ---")

fruits = ["apple", "banana", "cherry", "mango"]

for fruit in fruits:
    print(f"I love {fruit}!")

# How it works:
# Round 1: fruit = "apple"  -> prints "I love apple!"
# Round 2: fruit = "banana" -> prints "I love banana!"
# Round 3: fruit = "cherry" -> prints "I love cherry!"
# Round 4: fruit = "mango"  -> prints "I love mango!"
# No more items -> loop ends.


# ---- Looping through numbers ----
print("\n--- Looping through numbers ---")

scores = [85, 92, 78, 95, 88]

for score in scores:
    if score >= 90:
        print(f"Score {score}: Excellent!")
    else:
        print(f"Score {score}: Good job!")


# ---- Calculating with a loop ----
print("\n--- Calculating a total ---")

prices = [4.99, 2.50, 8.75, 1.25, 3.00]
total = 0

for price in prices:
    total = total + price  # Add each price to the running total
    print(f"  Added ${price:.2f} -> Running total: ${total:.2f}")

print(f"Grand total: ${total:.2f}")


# ---- Looping through a string ----
print("\n--- Looping through a string ---")

word = "Python"

for letter in word:
    print(f"Letter: {letter}")

# Each character in the string is visited one at a time:
# P -> y -> t -> h -> o -> n


# ---- Spelling out a word with positions ----
print("\n--- Letters with positions ---")

word = "Hello"
position = 1

for letter in word:
    print(f"Position {position}: '{letter}'")
    position = position + 1


# ---- Using for with range() ----
print("\n--- Using range() ---")

# range(5) gives you numbers 0, 1, 2, 3, 4 (5 numbers, starting from 0)
for i in range(5):
    print(f"Count: {i}")

# We'll cover range() in detail in the next lesson!


# ---- Counting items in a loop ----
print("\n--- Counting items ---")

colors = ["red", "blue", "green", "yellow", "blue", "red", "blue"]
blue_count = 0

for color in colors:
    if color == "blue":
        blue_count = blue_count + 1

print(f"Found 'blue' {blue_count} time(s) in the list!")


# ---- Building a new list from a loop ----
print("\n--- Building a new list ---")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)  # Add to the new list

print(f"Original: {numbers}")
print(f"Even numbers only: {even_numbers}")


# ---- Loop variable naming conventions ----
print("\n--- Naming conventions ---")

# Use DESCRIPTIVE names that tell you what each item is:

# GOOD - clear what each item represents:
students = ["Alice", "Bob", "Charlie"]
for student in students:
    print(f"Hello, {student}!")

# GOOD - "i" is standard for a simple counter:
for i in range(3):
    print(f"Iteration {i}")

# AVOID - unclear what "x" represents:
# for x in students:
#     print(x)

# Common conventions:
# - Single item from a list of items: student in students, fruit in fruits
# - Counter variable: i, j, k
# - Character in a string: char in text, letter in word


# ---- Looping with enumerate() ----
print("\n--- Using enumerate() for index + value ---")

# Sometimes you want both the position AND the item.
# enumerate() gives you both!

shopping_list = ["milk", "bread", "eggs", "butter"]

for index, item in shopping_list:
    print(f"{index + 1}. {item}")

# Wait -- the above would actually cause an error! Let's use enumerate properly:
print("\nWith enumerate():")
for index, item in enumerate(shopping_list):
    print(f"{index + 1}. {item}")

# enumerate gives you pairs: (0, "milk"), (1, "bread"), (2, "eggs"), ...


# ---- Practical examples ----

# Example 1: Finding the largest number
print("\n--- Finding the largest number ---")
numbers = [34, 67, 12, 89, 45, 23, 78]
largest = numbers[0]  # Start by assuming the first number is the largest

for num in numbers:
    if num > largest:
        largest = num  # Found a bigger one!

print(f"Numbers: {numbers}")
print(f"The largest number is: {largest}")


# Example 2: Creating a simple bar chart
print("\n--- Simple bar chart ---")
data = {"Python": 8, "JavaScript": 6, "Java": 5, "C++": 3}

for language, popularity in data.items():
    bar = "#" * popularity  # Repeat "#" that many times
    print(f"{language:12} | {bar} ({popularity})")


# Example 3: Checking for a value
print("\n--- Searching for a value ---")
names = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
search_for = "Charlie"
found = False

for name in names:
    if name == search_for:
        found = True

if found:
    print(f"Found {search_for} in the list!")
else:
    print(f"{search_for} is not in the list.")


# ---- The for/else pattern ----
print("\n--- for/else pattern ---")

# Python has a unique feature: you can put 'else' after a for loop!
# The else block runs ONLY if the loop completed WITHOUT hitting 'break'.
# (We'll learn about 'break' in lesson 08, but here's a preview)

numbers = [1, 3, 5, 7, 9]

for num in numbers:
    if num % 2 == 0:
        print(f"Found an even number: {num}")
        break
else:
    # This runs because no even number was found (no break happened)
    print("No even numbers found in the list!")


# --- WHAT JUST HAPPENED? ---
# A for loop takes a collection (list, string, range, etc.) and visits
# each item ONE AT A TIME. For each item, it runs all the indented code.
#
# The pattern is always:
#   for VARIABLE in COLLECTION:
#       do something with VARIABLE
#
# The VARIABLE changes each time through the loop to hold the current item.
# When there are no more items, the loop ends and Python moves on.


# --- KEY TAKEAWAYS ---
# 1. for loops iterate over each item in a sequence (list, string, range, etc.)
# 2. The loop variable holds the current item and changes each iteration
# 3. Use descriptive variable names: "student in students", not "x in y"
# 4. You can do anything inside a loop: calculate, filter, count, build lists
# 5. The loop body must be indented (4 spaces)
# 6. enumerate() gives you both the index and the item
# 7. for/else: the else block runs only if the loop completes without break


# --- TRY IT YOURSELF ---
# Challenge 1: Create a list of 5 temperatures in Celsius.
#              Loop through and convert each to Fahrenheit: F = C * 9/5 + 32
#
# Challenge 2: Loop through a string and count the number of vowels (a, e, i, o, u).
#
# Challenge 3: Create a list of numbers. Use a loop to create a new list
#              that contains only numbers greater than 10.
