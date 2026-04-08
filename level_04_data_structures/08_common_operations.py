# ============================================
# Level 4 - Lesson 8: Common Operations
# ============================================
# Real-life analogy: Think of a Swiss Army knife. It has
# one blade for cutting, a screwdriver for screws, a
# corkscrew for bottles. Each tool does ONE thing really
# well. Python gives you a collection of built-in "tools"
# that work on lists, tuples, dicts, and sets -- so you
# don't have to reinvent the wheel every time you need to
# check, count, pair, sort, or convert your data.
#
# What you'll learn:
# - "in" keyword -- checking if something is in a collection
# - len() -- getting the size of any collection
# - enumerate() -- getting index + value together in a loop
# - zip() -- pairing items from multiple lists
# - sorted() with the key parameter
# - min(), max(), sum() on lists
# - Converting between types: list(), tuple(), set(), dict()
# - Unpacking with the * operator
# ============================================


# --- THE CODE ---

# ============================================
# PART 1: The "in" keyword -- Membership Check
# ============================================
# "in" is like asking a bouncer: "Is this name on the list?"
# It returns True or False.

print("=" * 50)
print("PART 1: The 'in' keyword")
print("=" * 50)

# Works on lists
colors = ["red", "green", "blue", "yellow"]
print("Is 'green' in colors?", "green" in colors)     # True
print("Is 'purple' in colors?", "purple" in colors)    # False
print("Is 'purple' NOT in colors?", "purple" not in colors)  # True

# Works on tuples
coordinates = (10, 20, 30)
print("\nIs 20 in coordinates?", 20 in coordinates)    # True

# Works on sets
vowels = {"a", "e", "i", "o", "u"}
print("Is 'a' in vowels?", "a" in vowels)             # True
print("Is 'x' in vowels?", "x" in vowels)             # False

# Works on dictionaries -- but it checks KEYS, not values!
ages = {"Alice": 25, "Bob": 30, "Charlie": 35}
print("\nIs 'Alice' in ages?", "Alice" in ages)        # True (key exists)
print("Is 25 in ages?", 25 in ages)                    # False! (25 is a value, not a key)
print("Is 25 in ages.values()?", 25 in ages.values())  # True (now we check values)

# Works on strings too!
message = "Hello, World!"
print("\nIs 'World' in message?", "World" in message)  # True
print("Is 'world' in message?", "world" in message)  # False (case-sensitive!)

# Practical example: checking user input
allowed_commands = ["start", "stop", "pause", "quit"]
user_command = "pause"

if user_command in allowed_commands:
    print(f"\n'{user_command}' is a valid command!")
else:
    print(f"\n'{user_command}' is NOT a valid command.")


# ============================================
# PART 2: len() -- Getting the Size
# ============================================
# len() is like counting how many items are in a bag.
# It works on ANY collection (and strings too).

print("\n" + "=" * 50)
print("PART 2: len() -- Getting the Size")
print("=" * 50)

my_list = [10, 20, 30, 40, 50]
my_tuple = ("a", "b", "c")
my_set = {1, 2, 3, 4}
my_dict = {"name": "Alice", "age": 25, "city": "Paris"}
my_string = "Hello!"

print(f"List {my_list} has {len(my_list)} items")       # 5
print(f"Tuple {my_tuple} has {len(my_tuple)} items")     # 3
print(f"Set {my_set} has {len(my_set)} items")           # 4
print(f"Dict {my_dict} has {len(my_dict)} keys")         # 3
print(f"String '{my_string}' has {len(my_string)} characters")  # 6

# Practical example: checking if a collection is empty
shopping_cart = []

if len(shopping_cart) == 0:
    print("\nYour cart is empty!")
# Shortcut: empty collections are "falsy" in Python
if not shopping_cart:
    print("Your cart is still empty! (using 'not' shortcut)")


# ============================================
# PART 3: enumerate() -- Index + Value Together
# ============================================
# Imagine a teacher calling roll. They don't just say names --
# they say "Number 1: Alice, Number 2: Bob, ..."
# enumerate() does exactly that: it gives you the position
# AND the item at the same time.

print("\n" + "=" * 50)
print("PART 3: enumerate() -- Index + Value")
print("=" * 50)

fruits = ["apple", "banana", "cherry", "date"]

# Without enumerate -- clunky way
print("Without enumerate (using a counter variable):")
index = 0
for fruit in fruits:
    print(f"  {index}: {fruit}")
    index += 1

# With enumerate -- clean and Pythonic!
print("\nWith enumerate (the Pythonic way):")
for index, fruit in enumerate(fruits):
    print(f"  {index}: {fruit}")

# You can change the starting number!
print("\nWith enumerate starting at 1 (for human-friendly numbering):")
for number, fruit in enumerate(fruits, start=1):
    print(f"  {number}. {fruit}")

# Practical example: a numbered menu
print("\n--- Restaurant Menu ---")
menu_items = ["Burger", "Pizza", "Salad", "Pasta", "Soup"]
for num, item in enumerate(menu_items, start=1):
    print(f"  {num}. {item}")
choice = 3  # Pretend the user chose 3
print(f"\nYou chose: {menu_items[choice - 1]}")  # Salad (subtract 1 for 0-based index)

# enumerate() returns tuples of (index, value)
# You can see this if you convert it to a list:
print("\nWhat enumerate actually produces:")
print(list(enumerate(fruits)))
# [(0, 'apple'), (1, 'banana'), (2, 'cherry'), (3, 'date')]


# ============================================
# PART 4: zip() -- Pairing Items Together
# ============================================
# Imagine a zipper on a jacket. It takes teeth from the
# left side and teeth from the right side and pairs them
# up, one by one. zip() does the same with lists!

print("\n" + "=" * 50)
print("PART 4: zip() -- Pairing Items")
print("=" * 50)

names = ["Alice", "Bob", "Charlie"]
scores = [95, 87, 72]

# Pair names with their scores
print("Paired names and scores:")
for name, score in zip(names, scores):
    print(f"  {name}: {score}")

# You can zip more than two lists!
cities = ["New York", "London", "Tokyo"]
countries = ["USA", "UK", "Japan"]
populations = [8_336_817, 8_982_000, 13_960_000]

print("\nCity information (zipping 3 lists):")
for city, country, pop in zip(cities, countries, populations):
    print(f"  {city}, {country} -- Population: {pop:,}")

# What if lists have different lengths?
# zip() stops at the SHORTEST list!
short_list = [1, 2, 3]
long_list = ["a", "b", "c", "d", "e"]

print("\nZipping lists of different lengths:")
print(list(zip(short_list, long_list)))
# [(1, 'a'), (2, 'b'), (3, 'c')]  -- items "d" and "e" are dropped!

# Practical example: creating a dictionary from two lists
keys = ["name", "age", "city"]
values = ["Alice", 25, "Paris"]

person = dict(zip(keys, values))
print(f"\nDictionary from zip: {person}")
# {'name': 'Alice', 'age': 25, 'city': 'Paris'}

# Combining zip and enumerate
print("\nUsing zip AND enumerate together:")
students = ["Alice", "Bob", "Charlie"]
grades = ["A", "B+", "A-"]

for rank, (student, grade) in enumerate(zip(students, grades), start=1):
    print(f"  {rank}. {student} -- Grade: {grade}")


# ============================================
# PART 5: sorted() with key parameter
# ============================================
# sorted() creates a NEW sorted list from any collection.
# The "key" parameter tells Python HOW to sort.
# Think of it like telling a librarian: "Sort these books
# by title" vs "Sort these books by number of pages."

print("\n" + "=" * 50)
print("PART 5: sorted() with key parameter")
print("=" * 50)

# Basic sorting
numbers = [42, 7, 15, 3, 99, 23]
print(f"Original: {numbers}")
print(f"Sorted:   {sorted(numbers)}")                # Ascending
print(f"Reversed: {sorted(numbers, reverse=True)}")   # Descending
print(f"Original unchanged: {numbers}")  # sorted() does NOT modify the original!

# Sorting strings (alphabetical)
words = ["banana", "Apple", "cherry", "Date"]
print(f"\nDefault sort: {sorted(words)}")
# ['Apple', 'Date', 'banana', 'cherry'] -- uppercase comes first!

# Sort case-insensitively using key
print(f"Case-insensitive: {sorted(words, key=str.lower)}")
# ['Apple', 'banana', 'cherry', 'Date']

# Sort by length of the word
print(f"By length: {sorted(words, key=len)}")
# ['Date', 'Apple', 'banana', 'cherry']

# Sort a list of tuples
students = [("Alice", 88), ("Bob", 95), ("Charlie", 72), ("Diana", 91)]
print(f"\nStudents: {students}")

# Sort by score (second element of each tuple)
by_score = sorted(students, key=lambda student: student[1])
print(f"By score (ascending):  {by_score}")

by_score_desc = sorted(students, key=lambda student: student[1], reverse=True)
print(f"By score (descending): {by_score_desc}")

# Sort a list of dictionaries
products = [
    {"name": "Laptop", "price": 999},
    {"name": "Mouse", "price": 25},
    {"name": "Keyboard", "price": 75},
    {"name": "Monitor", "price": 350},
]

by_price = sorted(products, key=lambda p: p["price"])
print("\nProducts sorted by price:")
for product in by_price:
    print(f"  {product['name']}: ${product['price']}")


# ============================================
# PART 6: min(), max(), sum()
# ============================================
# These are like having a calculator built right
# into Python. Instead of writing loops to find the
# biggest or smallest number, just ask Python!

print("\n" + "=" * 50)
print("PART 6: min(), max(), sum()")
print("=" * 50)

scores = [85, 92, 78, 95, 88, 73, 91]
print(f"Scores: {scores}")
print(f"Highest score: {max(scores)}")     # 95
print(f"Lowest score:  {min(scores)}")     # 73
print(f"Total:         {sum(scores)}")     # 602
print(f"Average:       {sum(scores) / len(scores):.1f}")  # 86.0

# Works on strings too (alphabetical order)
names = ["Charlie", "Alice", "Bob"]
print(f"\nNames: {names}")
print(f"First alphabetically:  {min(names)}")  # Alice
print(f"Last alphabetically:   {max(names)}")  # Charlie

# Using key parameter with min/max
words = ["elephant", "cat", "butterfly", "ant"]
print(f"\nWords: {words}")
print(f"Shortest word: {min(words, key=len)}")  # ant
print(f"Longest word:  {max(words, key=len)}")  # butterfly

# With dictionaries -- find the student with the best score
student_scores = {"Alice": 88, "Bob": 95, "Charlie": 72, "Diana": 91}
best_student = max(student_scores, key=lambda name: student_scores[name])
worst_student = min(student_scores, key=lambda name: student_scores[name])
print(f"\nStudent scores: {student_scores}")
print(f"Best student:  {best_student} ({student_scores[best_student]})")
print(f"Worst student: {worst_student} ({student_scores[worst_student]})")

# sum() with a start value
prices = [9.99, 24.50, 3.75]
tax = 5.00
total_with_tax = sum(prices, tax)  # starts the sum at 5.00 instead of 0
print(f"\nPrices: {prices}")
print(f"Tax:    ${tax}")
print(f"Total:  ${total_with_tax:.2f}")


# ============================================
# PART 7: Converting Between Types
# ============================================
# Sometimes you need to switch a collection from one type
# to another. It's like pouring water from a glass into a
# bottle -- same water, different container!

print("\n" + "=" * 50)
print("PART 7: Converting Between Types")
print("=" * 50)

# ---- list() -- Convert to list ----
print("--- list() ---")

# Tuple to list (when you need to modify it)
my_tuple = (1, 2, 3, 4, 5)
my_list = list(my_tuple)
print(f"Tuple {my_tuple} -> List {my_list}")

# Set to list (to get a specific order)
my_set = {30, 10, 20, 40}
my_list = list(my_set)
print(f"Set {my_set} -> List {my_list}")

# String to list (splits into individual characters)
my_string = "Hello"
my_list = list(my_string)
print(f"String '{my_string}' -> List {my_list}")

# Dictionary keys/values to list
my_dict = {"a": 1, "b": 2, "c": 3}
print(f"Dict keys -> List {list(my_dict.keys())}")
print(f"Dict values -> List {list(my_dict.values())}")
print(f"Dict items -> List {list(my_dict.items())}")

# ---- tuple() -- Convert to tuple ----
print("\n--- tuple() ---")

# List to tuple (when you want to "freeze" a list)
colors = ["red", "green", "blue"]
colors_tuple = tuple(colors)
print(f"List {colors} -> Tuple {colors_tuple}")

# ---- set() -- Convert to set ----
print("\n--- set() ---")

# List to set (removes duplicates!)
numbers_with_dupes = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique_numbers = set(numbers_with_dupes)
print(f"List {numbers_with_dupes}")
print(f"  -> Set {unique_numbers}")    # {1, 2, 3, 4}

# Great trick: remove duplicates from a list while keeping it a list
clean_list = list(set(numbers_with_dupes))
print(f"  -> Clean list {clean_list}")
# Note: the order might change! Sets don't preserve order.

# String to set (unique characters)
word = "mississippi"
unique_chars = set(word)
print(f"\nString '{word}' -> Set {unique_chars}")

# ---- dict() -- Convert to dictionary ----
print("\n--- dict() ---")

# List of tuples to dictionary
pairs = [("name", "Alice"), ("age", 25), ("city", "Paris")]
person = dict(pairs)
print(f"List of tuples {pairs}")
print(f"  -> Dict {person}")

# Two lists to dictionary (using zip!)
keys = ["x", "y", "z"]
values = [10, 20, 30]
coordinates = dict(zip(keys, values))
print(f"\nTwo lists -> Dict {coordinates}")

# ---- Quick reference ----
print("\n--- Conversion Quick Reference ---")
original = [1, 2, 2, 3, 3, 3]
print(f"Original list: {original}")
print(f"  list(...)  -> {list(original)}")
print(f"  tuple(...) -> {tuple(original)}")
print(f"  set(...)   -> {set(original)}")   # Removes duplicates!


# ============================================
# PART 8: Unpacking with the * operator
# ============================================
# Unpacking is like opening a gift box and taking each
# item out separately. The * operator says "spread out
# all the items" or "grab the rest of the items."

print("\n" + "=" * 50)
print("PART 8: Unpacking with * operator")
print("=" * 50)

# ---- Basic unpacking (we saw this with tuples) ----
coordinates = (10, 20, 30)
x, y, z = coordinates
print(f"Unpacked coordinates: x={x}, y={y}, z={z}")

# ---- Star unpacking: grab the rest ----
numbers = [1, 2, 3, 4, 5, 6, 7]

first, *rest = numbers
print(f"\nfirst, *rest = {numbers}")
print(f"  first = {first}")     # 1
print(f"  rest  = {rest}")      # [2, 3, 4, 5, 6, 7]

first, *middle, last = numbers
print(f"\nfirst, *middle, last = {numbers}")
print(f"  first  = {first}")    # 1
print(f"  middle = {middle}")   # [2, 3, 4, 5, 6]
print(f"  last   = {last}")     # 7

*start, second_last, last = numbers
print(f"\n*start, second_last, last = {numbers}")
print(f"  start       = {start}")         # [1, 2, 3, 4, 5]
print(f"  second_last = {second_last}")   # 6
print(f"  last        = {last}")          # 7

# ---- Unpacking in function calls ----
# The * operator can also "spread" a list into individual arguments

def greet(name, age, city):
    print(f"  Hi, I'm {name}, {age} years old, from {city}!")

info = ["Alice", 25, "Paris"]
print("\nUsing * to unpack a list into function arguments:")
greet(*info)  # Same as greet("Alice", 25, "Paris")

# ---- Unpacking to merge lists ----
list_a = [1, 2, 3]
list_b = [4, 5, 6]
list_c = [7, 8, 9]

merged = [*list_a, *list_b, *list_c]
print(f"\nMerging lists with *:")
print(f"  {list_a} + {list_b} + {list_c}")
print(f"  = {merged}")

# ---- Unpacking to merge dictionaries with ** ----
defaults = {"color": "blue", "size": "medium", "font": "Arial"}
custom = {"color": "red", "size": "large"}

# ** unpacks dictionary key-value pairs
combined = {**defaults, **custom}
print(f"\nMerging dicts with **:")
print(f"  Defaults: {defaults}")
print(f"  Custom:   {custom}")
print(f"  Combined: {combined}")
# Notice: custom values override defaults! ("color" becomes "red")

# ---- Using * to ignore values you don't need ----
record = ("Alice", 25, "Paris", "Engineer", "alice@email.com")
name, age, *_ = record  # _ is a convention for "I don't care about these"
print(f"\nIgnoring extra values: name={name}, age={age}")
# We only needed the first two values.


# --- WHAT JUST HAPPENED? ---
#
# We explored 8 powerful built-in tools that work across all collections:
#
# 1. "in" keyword: Checks if something exists in a collection.
#    - "apple" in fruits -> True or False
#    - For dicts, "in" checks KEYS, not values.
#
# 2. len(): Returns the number of items in any collection.
#    - len([1, 2, 3]) -> 3
#    - Works on lists, tuples, sets, dicts, and strings.
#
# 3. enumerate(): Gives you (index, value) pairs in a loop.
#    - for i, item in enumerate(my_list):
#    - Use start=1 for human-friendly numbering.
#
# 4. zip(): Pairs up items from two or more lists.
#    - for name, score in zip(names, scores):
#    - Stops at the shortest list.
#    - Great for creating dictionaries: dict(zip(keys, values))
#
# 5. sorted(): Returns a NEW sorted list (does not change the original).
#    - key parameter tells Python HOW to sort.
#    - key=len sorts by length, key=str.lower ignores case.
#    - Use reverse=True for descending order.
#
# 6. min(), max(), sum(): Quick math on collections.
#    - Also support the key parameter.
#    - sum() has an optional start value.
#
# 7. Type conversions: Switch between list, tuple, set, dict.
#    - set() removes duplicates.
#    - dict() needs pairs (list of tuples or zip).
#    - list() is great for "unfreezing" tuples or sets.
#
# 8. Unpacking with * and **:
#    - first, *rest = my_list (star grabs the extras)
#    - merged = [*list_a, *list_b] (star spreads items out)
#    - combined = {**dict_a, **dict_b} (double star for dicts)


# --- KEY TAKEAWAYS ---
#
# 1. "in" is the fastest way to check membership. Use it everywhere.
# 2. len() works on ALL collections and strings.
# 3. enumerate() replaces manual counter variables in loops.
# 4. zip() pairs items from multiple lists -- stops at the shortest.
# 5. sorted() returns a NEW list; use key= to control sort order.
# 6. min(), max(), sum() save you from writing manual loops.
# 7. Convert freely between list, tuple, set, and dict.
#    set() is the quick trick for removing duplicates.
# 8. * unpacking is a powerful Pythonic tool for splitting,
#    merging, and spreading collections.


# --- TRY IT YOURSELF ---
#
# 1. Create a list of 10 numbers. Use min(), max(), sum() to find the
#    smallest, largest, and average.
#
# 2. Create two lists: one of country names, one of capitals.
#    Use zip() to print "The capital of [country] is [capital]."
#
# 3. Create a list with duplicate values. Use set() to remove the
#    duplicates, then convert back to a sorted list.
#
# 4. Use enumerate() to print a numbered to-do list starting at 1.
#
# 5. Create a list of words. Use sorted() with key=len to sort them
#    from shortest to longest. Then use reverse=True to flip it.
#
# 6. Try unpacking: given scores = [90, 85, 78, 92, 88], use
#    first, *middle, last = scores and print each part.
#
# 7. Merge two dictionaries using ** unpacking. What happens when
#    both dictionaries have the same key?
