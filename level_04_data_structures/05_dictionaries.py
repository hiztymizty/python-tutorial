# ============================================
# Level 4 - Lesson 5: Dictionaries
# ============================================
# Real-life analogy: A dictionary is like a real dictionary
# or phone book. Instead of looking things up by position
# (like index 0, 1, 2...), you look them up by NAME.
#
#   Phone book:  "Alice" -> "555-1234"
#   Real dict:   "python" -> "a programming language"
#   Python dict: {"name": "Alice", "age": 30}
#
# Every entry has a KEY (the label) and a VALUE (the data).
#
# What you'll learn:
# - Creating dicts with {} -- key: value pairs
# - Accessing values by key: dict[key] and .get(key)
# - Adding and updating items
# - .keys(), .values(), .items()
# - .update() -- merge dictionaries
# - .pop() -- remove by key
# - Checking if key exists with "in"
# - Looping through dictionaries
# ============================================


# --- THE CODE ---

# ---- Creating a dictionary ----
# Use curly braces {} with key: value pairs.

person = {
    "name": "Alice",
    "age": 30,
    "city": "New York",
    "is_student": False,
}
print("Person:", person)

# Keys can be strings, numbers, or tuples (anything immutable).
# Values can be ANYTHING.

scores = {
    "math": 92,
    "english": 85,
    "science": 88,
}
print("Scores:", scores)

# An empty dictionary
empty = {}
print("Empty dict:", empty)


# ---- Accessing values by key ----
print("\n--- Accessing values ---")

# Method 1: Square bracket notation -- dict[key]
print("Name:", person["name"])       # Alice
print("Age:", person["age"])         # 30
print("Math score:", scores["math"]) # 92

# WARNING: If the key doesn't exist, you get a KeyError!
# print(person["phone"])  # <-- This would crash!

# Method 2: .get(key) -- SAFE access (returns None if missing)
print("\nUsing .get():")
print("Name:", person.get("name"))          # Alice
print("Phone:", person.get("phone"))        # None (no crash!)
print("Phone:", person.get("phone", "N/A")) # "N/A" (custom default)

# .get() is the SAFER option. Use it when you're not 100% sure
# the key exists.


# ---- Adding and updating items ----
print("\n--- Adding and updating ---")
print("Before:", person)

# Add a new key-value pair:
person["phone"] = "555-1234"
print("After adding phone:", person)

# Update an existing value:
person["age"] = 31    # Happy birthday!
print("After updating age:", person)

# You can also add any type of value:
person["hobbies"] = ["reading", "hiking", "coding"]
print("After adding hobbies:", person)


# ---- .keys(), .values(), .items() ----
print("\n--- keys, values, items ---")

print("Keys:", list(person.keys()))
# ['name', 'age', 'city', 'is_student', 'phone', 'hobbies']

print("Values:", list(person.values()))
# ['Alice', 31, 'New York', False, '555-1234', ['reading', 'hiking', 'coding']]

print("Items (key-value pairs):")
for key, value in person.items():
    print(f"  {key}: {value}")


# ---- .update() -- merge dictionaries ----
print("\n--- Merging with .update() ---")
defaults = {"color": "blue", "size": "medium", "font": "Arial"}
user_prefs = {"color": "red", "font": "Helvetica"}

# .update() merges user_prefs INTO defaults
# Matching keys get overwritten, new keys get added.
defaults.update(user_prefs)
print("After update:", defaults)
# {'color': 'red', 'size': 'medium', 'font': 'Helvetica'}

# You can also merge with the | operator (Python 3.9+):
dict_a = {"x": 1, "y": 2}
dict_b = {"y": 3, "z": 4}
merged = dict_a | dict_b
print("Merged with |:", merged)  # {'x': 1, 'y': 3, 'z': 4}


# ---- .pop() -- remove by key ----
print("\n--- Removing items ---")
print("Before:", scores)

# .pop(key) removes the key and RETURNS the value
removed_value = scores.pop("english")
print(f"Removed 'english': {removed_value}")
print("After pop:", scores)

# .pop(key, default) avoids crash if key missing
result = scores.pop("history", "not found")
print(f"Pop 'history': {result}")  # 'not found' (no crash)

# del statement also removes a key
del scores["science"]
print("After del 'science':", scores)

# .clear() removes EVERYTHING
temp_dict = {"a": 1, "b": 2}
temp_dict.clear()
print("After clear:", temp_dict)  # {}


# ---- Checking if a key exists with "in" ----
print("\n--- Checking keys ---")
person_check = {"name": "Bob", "age": 25, "city": "London"}

print("Is 'name' a key?", "name" in person_check)        # True
print("Is 'phone' a key?", "phone" in person_check)       # False
print("Is 'phone' NOT a key?", "phone" not in person_check)  # True

# IMPORTANT: "in" checks KEYS, not values!
print("Is 'Bob' a key?", "Bob" in person_check)           # False
# "Bob" is a VALUE, not a key.

# To check values:
print("Is 'Bob' a value?", "Bob" in person_check.values())  # True


# ---- Looping through dictionaries ----
print("\n--- Looping ---")
menu = {
    "burger": 8.99,
    "fries": 3.49,
    "soda": 1.99,
    "salad": 7.49,
}

# Loop through keys only (default behavior)
print("Menu items:")
for item in menu:
    print(f"  {item}")

# Loop through keys and values together
print("\nFull menu:")
for item, price in menu.items():
    print(f"  {item}: ${price:.2f}")

# Loop through values only
total = 0
for price in menu.values():
    total += price
print(f"\nTotal of all items: ${total:.2f}")

# Finding the most expensive item
most_expensive = ""
highest_price = 0
for item, price in menu.items():
    if price > highest_price:
        highest_price = price
        most_expensive = item
print(f"Most expensive: {most_expensive} (${highest_price:.2f})")


# ---- Practical example: word counter ----
print("\n--- Practical: Word Counter ---")
sentence = "the cat sat on the mat the cat wore a hat"
words = sentence.split()  # Split into a list of words

word_count = {}
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(f"Sentence: '{sentence}'")
print("Word counts:", word_count)

# Simpler way using .get():
word_count2 = {}
for word in words:
    word_count2[word] = word_count2.get(word, 0) + 1
print("Same result:", word_count2)


# --- WHAT JUST HAPPENED? ---
#
# 1. We created dictionaries with curly braces {key: value}.
#    Each item has a KEY (the label) and a VALUE (the data).
#
# 2. We accessed values using dict["key"] and dict.get("key").
#    .get() is safer because it returns None instead of crashing.
#
# 3. We added new items: dict["new_key"] = value
#    We updated existing items the same way: dict["key"] = new_value
#
# 4. We used .keys(), .values(), and .items() to get different views.
#    .items() is the most useful for looping (gives both key and value).
#
# 5. We merged dictionaries with .update() and the | operator.
#    Later values overwrite earlier ones when keys conflict.
#
# 6. We removed items with .pop() and del.
#    .pop() returns the value; del just removes it.
#
# 7. "in" checks for KEYS, not values.
#    Use "in dict.values()" to check for values.
#
# 8. We built a word counter -- a very common dictionary pattern.
#    .get(key, 0) is the clean way to handle missing keys.


# --- KEY TAKEAWAYS ---
#
# 1. Dictionaries store KEY: VALUE pairs. Keys must be unique.
# 2. Use dict["key"] when you KNOW the key exists.
#    Use dict.get("key") when you're not sure (avoids KeyError).
# 3. Adding and updating use the same syntax: dict["key"] = value.
# 4. .items() is your best friend for looping through dictionaries.
# 5. "in" checks KEYS by default, not values.
# 6. Dictionaries are MUTABLE -- you can change them.
# 7. Keys must be immutable (strings, numbers, tuples). Not lists!
# 8. Dictionaries are one of the most-used data structures in Python.


# --- TRY IT YOURSELF ---
#
# 1. Create a dictionary for your favorite movie:
#    Keys: "title", "year", "director", "rating"
#    Print each value using both dict["key"] and dict.get("key").
#
# 2. Create a score tracker: start with an empty dictionary.
#    Add 3 players with their scores. Update one player's score.
#    Remove one player. Print the remaining players and scores.
#
# 3. Given this dictionary:
#    inventory = {"apples": 5, "bananas": 12, "oranges": 3, "grapes": 8}
#    Loop through and print only items where quantity is > 5.
#
# 4. Build a character counter: given a string, count how many
#    times each character appears using a dictionary.
#    Example: "hello" -> {"h": 1, "e": 1, "l": 2, "o": 1}
#
# 5. Create two dictionaries and merge them with .update().
#    What happens when both have the same key?
