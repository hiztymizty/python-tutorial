# ============================================
# Level 4 - Lesson 4: Tuples
# ============================================
# Real-life analogy: A tuple is like a sealed envelope.
# Once you put items inside and seal it, you CANNOT change
# what's inside. You can look at the contents, but you can't
# add, remove, or swap anything. This makes tuples perfect
# for data that should NEVER change -- like GPS coordinates,
# days of the week, or RGB color values.
#
# What you'll learn:
# - Creating tuples with ()
# - Tuples are immutable (can't change after creation)
# - When to use tuples vs lists
# - Tuple unpacking
# - Single-element tuple gotcha: (1,) not (1)
# - Tuple methods: .count(), .index()
# - Tuples as dictionary keys (because immutable)
# ============================================


# --- THE CODE ---

# ---- Creating tuples ----
# Use parentheses () to create a tuple.

coordinates = (10, 20)
print("Coordinates:", coordinates)

rgb_red = (255, 0, 0)
print("RGB Red:", rgb_red)

days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday")
print("Weekdays:", days)

# You can actually create a tuple WITHOUT parentheses (just commas):
another_tuple = 1, 2, 3
print("Created without parens:", another_tuple)
print("Type:", type(another_tuple))  # <class 'tuple'>

# An empty tuple
empty = ()
print("Empty tuple:", empty)


# ---- The single-element tuple GOTCHA ----
# This is one of the trickiest things in Python!

print("\n--- Single-element tuple gotcha ---")
not_a_tuple = (42)       # This is just the number 42 in parentheses!
print(f"(42) is: {not_a_tuple}, type: {type(not_a_tuple)}")  # int!

real_tuple = (42,)        # The comma makes it a tuple!
print(f"(42,) is: {real_tuple}, type: {type(real_tuple)}")    # tuple!

also_a_tuple = 42,        # Even without parens, the comma matters
print(f"42, is: {also_a_tuple}, type: {type(also_a_tuple)}")  # tuple!

# Remember: it's the COMMA that makes a tuple, not the parentheses!


# ---- Accessing tuple items ----
# Indexing and slicing work exactly like lists.

print("\n--- Accessing items ---")
print("First day:", days[0])           # Monday
print("Last day:", days[-1])           # Friday
print("Middle days:", days[1:4])       # ('Tuesday', 'Wednesday', 'Thursday')
print("Number of days:", len(days))    # 5


# ---- Tuples are IMMUTABLE ----
# You CANNOT change a tuple after creation.

print("\n--- Immutability ---")
print("Trying to change a tuple item...")
try:
    days[0] = "Sunday"       # This will cause an error!
except TypeError as e:
    print(f"Error: {e}")
    # 'tuple' object does not support item assignment

# You also can't append, insert, remove, or sort a tuple.
# Tuples simply don't have those methods.

# If you need to "change" a tuple, you create a NEW one:
original = (1, 2, 3)
modified = original + (4, 5)   # Concatenation creates a new tuple
print(f"Original: {original}")
print(f"Modified: {modified}")  # (1, 2, 3, 4, 5)


# ---- Tuple unpacking ----
# This is one of the most useful features of tuples!

print("\n--- Tuple unpacking ---")
point = (100, 200)
x, y = point
print(f"x = {x}, y = {y}")

# Works great with functions that return multiple values
# (Behind the scenes, they actually return a tuple!)
color = (255, 128, 0)
red, green, blue = color
print(f"R={red}, G={green}, B={blue}")

# Unpacking with * to capture extras
numbers = (1, 2, 3, 4, 5)
first, *rest = numbers
print(f"first = {first}, rest = {rest}")  # rest is a LIST, not a tuple!

# The classic swap trick uses tuple unpacking:
a = 10
b = 20
print(f"\nBefore swap: a={a}, b={b}")
a, b = b, a    # Swap! (actually tuple packing then unpacking)
print(f"After swap: a={a}, b={b}")


# ---- Tuple methods ----
# Tuples only have TWO methods (because they can't be changed).

print("\n--- Tuple methods ---")
grades = (90, 85, 92, 85, 88, 85)

# .count() -- how many times a value appears
print("How many 85s?", grades.count(85))     # 3

# .index() -- find the first position of a value
print("First 85 at index:", grades.index(85))  # 1


# ---- When to use tuples vs lists ----
print("\n--- Tuples vs Lists ---")

# USE A TUPLE when:
# 1. Data should NOT change (coordinates, config values)
# 2. You want to use it as a dictionary key (lists can't be keys!)
# 3. You're returning multiple values from a function
# 4. You want to signal "this data is fixed" to other programmers

# USE A LIST when:
# 1. You need to add, remove, or change items
# 2. The collection will grow or shrink over time
# 3. You need to sort or rearrange items

# Example: GPS coordinates should NEVER change
home = (40.7128, -74.0060)    # Tuple -- fixed!
print(f"Home coordinates: {home}")

# Example: A shopping list changes all the time
shopping = ["milk", "eggs"]   # List -- will change!
shopping.append("bread")
print(f"Shopping list: {shopping}")


# ---- Tuples as dictionary keys ----
# Because tuples are immutable, they CAN be used as dictionary keys.
# Lists CANNOT (because they can change, which would break the dictionary).

print("\n--- Tuples as dictionary keys ---")
# Mapping grid coordinates to what's at that position
grid = {
    (0, 0): "start",
    (1, 0): "wall",
    (1, 1): "path",
    (2, 2): "treasure",
}

print(f"What's at (0, 0)? {grid[(0, 0)]}")   # start
print(f"What's at (2, 2)? {grid[(2, 2)]}")   # treasure

# This would NOT work with lists:
# grid = {[0, 0]: "start"}  # TypeError: unhashable type: 'list'


# ---- Tuples inside lists, and vice versa ----
print("\n--- Mixing tuples and lists ---")

# A list of coordinate tuples (common pattern!)
cities = [
    ("New York", 40.71, -74.01),
    ("London", 51.51, -0.13),
    ("Tokyo", 35.68, 139.69),
]

for city, lat, lon in cities:
    print(f"  {city}: latitude {lat}, longitude {lon}")

# You can convert between them:
my_list = [1, 2, 3]
my_tuple = tuple(my_list)      # list -> tuple
back_to_list = list(my_tuple)  # tuple -> list
print(f"\nList: {my_list}")
print(f"Tuple: {my_tuple}")
print(f"Back to list: {back_to_list}")


# --- WHAT JUST HAPPENED? ---
#
# 1. We created tuples with parentheses () and with commas.
#    coordinates = (10, 20)  -- or --  coordinates = 10, 20
#
# 2. We discovered the single-element gotcha:
#    (42) is just the number 42. You need (42,) for a tuple!
#    The COMMA is what makes a tuple, not the parentheses.
#
# 3. We tried to change a tuple and got a TypeError.
#    Tuples are sealed -- they cannot be modified.
#
# 4. We unpacked tuples into separate variables.
#    x, y = (10, 20) gives us x=10, y=20.
#    This is one of the most common uses of tuples.
#
# 5. We used tuples as dictionary keys.
#    Because tuples are immutable, Python can use them as keys.
#    Lists are mutable, so they CAN'T be dictionary keys.
#
# 6. We saw that tuples only have 2 methods: .count() and .index().
#    Compared to lists which have 11+ methods.


# --- KEY TAKEAWAYS ---
#
# 1. Tuples use () and are IMMUTABLE (sealed envelope).
# 2. Single-element tuple needs a trailing comma: (42,) not (42).
# 3. Tuples are for data that shouldn't change.
# 4. Lists are for data that needs to grow, shrink, or be modified.
# 5. Tuples can be dictionary keys; lists cannot.
# 6. Tuple unpacking (a, b = tuple) is incredibly useful.
# 7. The swap trick (a, b = b, a) uses tuple unpacking behind the scenes.


# --- TRY IT YOURSELF ---
#
# 1. Create a tuple with your (city, state/country, zip_code).
#    Unpack it into three variables and print each one.
#
# 2. Try to change one item in your tuple. Read the error message.
#
# 3. Create a single-element tuple. Verify it's actually a tuple
#    by printing its type. Remember the comma!
#
# 4. Create a dictionary that maps (row, column) tuples to values
#    (like a tic-tac-toe board). Access a few values.
#
# 5. Use the swap trick to swap two variables:
#    first_name = "Jane"
#    last_name = "Smith"
#    # Swap them so first_name = "Smith" and last_name = "Jane"
