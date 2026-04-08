# ============================================
# Level 4 - Lesson 3: List Iteration
# ============================================
# Real-life analogy: Imagine a teacher calling attendance.
# She goes down the list of students one by one -- that's
# iterating! Sometimes she also reads the seat number
# (that's enumerate). Sometimes she only calls students
# who are present (that's filtering).
#
# What you'll learn:
# - Looping through lists with for
# - Unpacking: a, b, c = [1, 2, 3]
# - enumerate() -- get index AND value
# - Looping with conditions (filtering)
# - Common patterns: sum, find max, find item
# ============================================


# --- THE CODE ---

# ---- Basic for loop over a list ----
fruits = ["apple", "banana", "cherry", "date"]

print("--- Basic loop ---")
for fruit in fruits:
    print(f"I like {fruit}")

# Each time through the loop, "fruit" holds the next item.
# First pass: fruit = "apple"
# Second pass: fruit = "banana"
# ... and so on.


# ---- Looping with index (the old way vs the Python way) ----
print("\n--- Looping with index (old way) ---")
# You CAN use range(len(list)), but there's a better way...
for i in range(len(fruits)):
    print(f"Index {i}: {fruits[i]}")


# ---- enumerate() -- the Pythonic way to get index AND value ----
print("\n--- enumerate() -- the Pythonic way ---")
for index, fruit in enumerate(fruits):
    print(f"Index {index}: {fruit}")

# enumerate() gives you BOTH the position number and the item.
# It's like the teacher reading "Seat 1: Alice, Seat 2: Bob..."

# You can start counting from a different number:
print("\n--- enumerate with start=1 ---")
for position, fruit in enumerate(fruits, start=1):
    print(f"#{position}: {fruit}")


# ---- Unpacking a list into variables ----
print("\n--- Unpacking ---")
coordinates = [10, 20, 30]
x, y, z = coordinates
print(f"x={x}, y={y}, z={z}")

# This works with any list, but the number of variables
# must MATCH the number of items!
first, second, third, fourth = fruits
print(f"first={first}, last={fourth}")

# Unpacking with * to capture "the rest"
numbers = [1, 2, 3, 4, 5, 6, 7]
first, second, *rest = numbers
print(f"\nfirst={first}, second={second}, rest={rest}")
# rest = [3, 4, 5, 6, 7]

*beginning, last = numbers
print(f"beginning={beginning}, last={last}")
# beginning = [1, 2, 3, 4, 5, 6], last = 7

first, *middle, last = numbers
print(f"first={first}, middle={middle}, last={last}")
# first = 1, middle = [2, 3, 4, 5, 6], last = 7


# ---- Looping with conditions (filtering) ----
print("\n--- Filtering while looping ---")
scores = [85, 42, 91, 73, 55, 98, 67, 44, 88]

print("Passing scores (60 or above):")
for score in scores:
    if score >= 60:
        print(f"  {score} -- PASS")

print("\nFailing scores (below 60):")
for score in scores:
    if score < 60:
        print(f"  {score} -- FAIL")

# Collecting filtered items into a new list
passing = []
for score in scores:
    if score >= 60:
        passing.append(score)
print(f"\nAll passing scores: {passing}")


# ---- Common Pattern 1: Summing a list ----
print("\n--- Common Pattern: Sum ---")
prices = [4.99, 12.50, 3.25, 8.75, 15.00]

total = 0
for price in prices:
    total += price     # same as: total = total + price
print(f"Prices: {prices}")
print(f"Total: ${total:.2f}")

# Python has a built-in shortcut:
print(f"Total (using sum()): ${sum(prices):.2f}")


# ---- Common Pattern 2: Finding the maximum ----
print("\n--- Common Pattern: Find Max ---")
temperatures = [72, 85, 63, 91, 78, 69, 88]

# Manual way (without using max())
highest = temperatures[0]    # Start by assuming the first is highest
for temp in temperatures:
    if temp > highest:
        highest = temp
print(f"Temperatures: {temperatures}")
print(f"Highest (manual): {highest}")

# Built-in shortcut:
print(f"Highest (using max()): {max(temperatures)}")
print(f"Lowest (using min()): {min(temperatures)}")


# ---- Common Pattern 3: Searching for an item ----
print("\n--- Common Pattern: Search ---")
names = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
search_for = "Charlie"

found = False
for i, name in enumerate(names):
    if name == search_for:
        print(f"Found '{search_for}' at index {i}!")
        found = True
        break   # Stop searching once found

if not found:
    print(f"'{search_for}' was not found.")


# ---- Common Pattern 4: Building a new list from an old one ----
print("\n--- Common Pattern: Transform ---")
words = ["hello", "world", "python", "is", "fun"]

# Make every word uppercase
uppercased = []
for word in words:
    uppercased.append(word.upper())
print(f"Original: {words}")
print(f"Uppercased: {uppercased}")

# Get the lengths of each word
lengths = []
for word in words:
    lengths.append(len(word))
print(f"Lengths: {lengths}")


# ---- Looping through a list of lists ----
print("\n--- Looping through a list of lists ---")
students = [
    ["Alice", 92],
    ["Bob", 78],
    ["Charlie", 85],
]

for name, score in students:
    status = "PASS" if score >= 80 else "FAIL"
    print(f"  {name}: {score} ({status})")


# --- WHAT JUST HAPPENED? ---
#
# 1. The basic "for item in list" loop visits each item one by one.
#    The variable name (like "fruit") is YOUR choice. Pick something
#    that makes the code read like English.
#
# 2. enumerate() gives you BOTH the index and the value.
#    It returns pairs: (0, "apple"), (1, "banana"), etc.
#    Use "for index, item in enumerate(list):" to capture both.
#
# 3. Unpacking lets you assign list items to separate variables:
#    x, y, z = [10, 20, 30]
#    The * operator captures leftover items into a list.
#
# 4. Filtering means checking a condition inside the loop and
#    only acting on items that match.
#
# 5. Common patterns:
#    - Summing: start with total = 0, add each item
#    - Finding max: start with the first item, compare each
#    - Searching: loop with enumerate, break when found
#    - Transforming: build a new list by appending modified items


# --- KEY TAKEAWAYS ---
#
# 1. "for item in list:" is the standard way to loop through a list.
# 2. Use enumerate() when you need the index too -- don't use range(len(...)).
# 3. You can unpack a list into variables: a, b, c = [1, 2, 3].
# 4. Use * to capture "the rest" when unpacking.
# 5. Filter by combining loops with if statements.
# 6. Many patterns (sum, max, search, transform) follow the same loop structure.
# 7. Python has built-ins (sum, max, min) that replace common loop patterns.


# --- TRY IT YOURSELF ---
#
# 1. Create a list of 7 temperatures (in Fahrenheit).
#    Loop through them and print which are "Hot" (above 80)
#    and which are "Cool" (80 or below).
#
# 2. Use enumerate() to print a numbered grocery list:
#    "1. Milk"
#    "2. Eggs"
#    "3. Bread"
#    (Hint: use start=1)
#
# 3. Create a list of numbers. Write a loop that finds the
#    SMALLEST number without using min().
#
# 4. Given a list of words, create a new list that contains
#    only words longer than 4 characters.
#
# 5. Unpack this list into variables and print them:
#    person = ["Alice", 30, "New York"]
#    Use: name, age, city = person
