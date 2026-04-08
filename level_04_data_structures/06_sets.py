# ============================================
# Level 4 - Lesson 6: Sets
# ============================================
# Real-life analogy: A set is like a bag of unique marbles.
# If you try to put in a marble that's already in the bag,
# it just... doesn't go in. The bag automatically rejects
# duplicates. Also, the marbles have no particular order --
# you just reach in and grab one.
#
# What you'll learn:
# - Creating sets with {} or set()
# - Sets contain only UNIQUE items
# - Adding (.add()) and removing (.remove(), .discard())
# - Set operations: union, intersection, difference
# - When to use sets
# - frozenset -- an immutable set
# ============================================


# --- THE CODE ---

# ---- Creating sets ----
# Use curly braces {} with values (NO key:value pairs -- that's a dict).

fruits = {"apple", "banana", "cherry"}
print("Fruits set:", fruits)

# Duplicates are automatically removed!
numbers = {1, 2, 3, 2, 1, 4, 3, 5}
print("Numbers set:", numbers)  # {1, 2, 3, 4, 5} -- no duplicates!

# GOTCHA: An empty {} creates a dict, NOT a set!
empty_dict = {}         # This is a dictionary!
empty_set = set()       # THIS is how you create an empty set!
print(f"\ntype of {{}}: {type(empty_dict)}")    # <class 'dict'>
print(f"type of set(): {type(empty_set)}")       # <class 'set'>

# Create a set from a list (great for removing duplicates!)
names_list = ["Alice", "Bob", "Alice", "Charlie", "Bob", "Alice"]
names_set = set(names_list)
print(f"\nList with dupes: {names_list}")
print(f"Set (no dupes): {names_set}")

# Create a set from a string (each character becomes an element)
letters = set("mississippi")
print(f"Unique letters in 'mississippi': {letters}")


# ---- Sets are UNORDERED ----
# Sets have NO index. You can't do my_set[0]!
# The order you see when printing may change.

print("\n--- Sets are unordered ---")
print("You CANNOT do fruits[0] -- sets have no index!")
# fruits[0]  # <-- This would crash with TypeError

# But you CAN check if something is in a set (very fast!)
print("Is 'apple' in fruits?", "apple" in fruits)     # True
print("Is 'mango' in fruits?", "mango" in fruits)      # False


# ---- Adding and removing items ----
print("\n--- Adding and removing ---")
colors = {"red", "green", "blue"}
print("Starting:", colors)

# .add() -- add ONE item
colors.add("yellow")
print("After add('yellow'):", colors)

# Adding a duplicate does nothing (no error, just ignored)
colors.add("red")
print("After add('red') again:", colors)  # Still the same

# .remove() -- remove an item (crashes if not found!)
colors.remove("green")
print("After remove('green'):", colors)
# colors.remove("purple")  # <-- Would crash with KeyError!

# .discard() -- remove an item (does NOT crash if missing)
colors.discard("purple")   # No error, even though "purple" isn't there
print("After discard('purple'):", colors)  # No change, no crash

# .pop() -- remove and return a RANDOM item (sets are unordered!)
popped = colors.pop()
print(f"Popped: {popped}")
print("After pop:", colors)

# .clear() -- remove everything
temp_set = {1, 2, 3}
temp_set.clear()
print("After clear:", temp_set)  # set()


# ---- Set operations ----
# This is where sets really shine!
# Think of Venn diagrams from math class.

print("\n--- Set operations ---")
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}
print(f"Set A: {set_a}")
print(f"Set B: {set_b}")

# UNION: everything from BOTH sets (no duplicates)
# Like combining two guest lists
print(f"\nUnion (A | B):        {set_a | set_b}")
print(f"Union (A.union(B)):   {set_a.union(set_b)}")
# {1, 2, 3, 4, 5, 6, 7, 8}

# INTERSECTION: only items in BOTH sets
# Like finding common friends
print(f"\nIntersection (A & B):              {set_a & set_b}")
print(f"Intersection (A.intersection(B)):  {set_a.intersection(set_b)}")
# {4, 5}

# DIFFERENCE: items in A but NOT in B
# Like "who's on my list but not on yours?"
print(f"\nDifference (A - B):             {set_a - set_b}")
print(f"Difference (A.difference(B)):   {set_a.difference(set_b)}")
# {1, 2, 3}

print(f"Difference (B - A):             {set_b - set_a}")
# {6, 7, 8}  -- Order matters for difference!

# SYMMETRIC DIFFERENCE: items in EITHER set but NOT both
# Like "who's unique to each list?"
print(f"\nSymmetric diff (A ^ B):                        {set_a ^ set_b}")
print(f"Symmetric diff (A.symmetric_difference(B)):    {set_a.symmetric_difference(set_b)}")
# {1, 2, 3, 6, 7, 8}


# ---- Subset and superset ----
print("\n--- Subset and superset ---")
small = {1, 2, 3}
big = {1, 2, 3, 4, 5}

print(f"Is {small} a subset of {big}?", small.issubset(big))       # True
print(f"Is {big} a superset of {small}?", big.issuperset(small))   # True
print(f"Is {small} a subset of {small}?", small.issubset(small))   # True (every set is a subset of itself)

# Do two sets share ANY items?
print(f"Are {small} and {big} disjoint?", small.isdisjoint(big))   # False (they share items)
no_overlap = {10, 20}
print(f"Are {small} and {no_overlap} disjoint?", small.isdisjoint(no_overlap))  # True


# ---- Practical: Removing duplicates from a list ----
print("\n--- Practical: Remove duplicates ---")
raw_data = [5, 3, 8, 3, 5, 1, 8, 2, 1, 5, 3]
unique_data = list(set(raw_data))   # Convert to set (removes dupes), back to list
print(f"Raw data: {raw_data}")
print(f"Unique data: {unique_data}")
# Note: the order might change! If order matters, there are other techniques.


# ---- Practical: Finding common and unique items ----
print("\n--- Practical: Common and unique ---")
my_hobbies = {"reading", "gaming", "hiking", "cooking"}
your_hobbies = {"gaming", "painting", "cooking", "swimming"}

common = my_hobbies & your_hobbies
only_mine = my_hobbies - your_hobbies
only_yours = your_hobbies - my_hobbies
all_hobbies = my_hobbies | your_hobbies

print(f"My hobbies: {my_hobbies}")
print(f"Your hobbies: {your_hobbies}")
print(f"We both enjoy: {common}")
print(f"Only I enjoy: {only_mine}")
print(f"Only you enjoy: {only_yours}")
print(f"All hobbies combined: {all_hobbies}")


# ---- frozenset -- an immutable set ----
print("\n--- frozenset ---")
# A frozenset is a set that CANNOT be changed (like tuple vs list).
# This means it CAN be used as a dictionary key or inside another set.

regular_set = {1, 2, 3}
frozen = frozenset([1, 2, 3])
print(f"Regular set: {regular_set}")
print(f"Frozen set: {frozen}")

# You can't add or remove from a frozenset:
try:
    frozen.add(4)
except AttributeError as e:
    print(f"Can't modify frozenset: {e}")

# But you can still do set operations:
other = frozenset([3, 4, 5])
print(f"Union of frozensets: {frozen | other}")
print(f"Intersection: {frozen & other}")

# Frozensets can be dictionary keys (regular sets cannot):
permissions = {
    frozenset(["read"]): "viewer",
    frozenset(["read", "write"]): "editor",
    frozenset(["read", "write", "delete"]): "admin",
}
print(f"Permissions: {permissions}")


# --- WHAT JUST HAPPENED? ---
#
# 1. We created sets with {} and set().
#    Sets automatically remove duplicates.
#    Empty set MUST use set(), not {} (that's a dict).
#
# 2. Sets are UNORDERED -- no indexing (no set[0]).
#    But "in" checks are very fast.
#
# 3. .add() adds an item, .remove() crashes if missing,
#    .discard() removes without crashing if missing.
#
# 4. Set operations work like Venn diagrams:
#    | (union) = everything
#    & (intersection) = only shared items
#    - (difference) = in first but not second
#    ^ (symmetric difference) = in either but not both
#
# 5. frozenset is an immutable set -- can't change it,
#    but can use it as a dict key or put it inside another set.


# --- KEY TAKEAWAYS ---
#
# 1. Sets store UNIQUE items only. Duplicates disappear automatically.
# 2. Sets are UNORDERED. You can't access by index.
# 3. Use set() for an empty set, NOT {}.
# 4. Set operations (union, intersection, difference) are powerful
#    tools for comparing collections.
# 5. "in" membership checks are much FASTER on sets than on lists.
# 6. Converting list -> set -> list is the quickest way to remove duplicates.
# 7. Use .discard() instead of .remove() if you're not sure the item exists.
# 8. frozenset = immutable set, usable as dict keys.


# --- TRY IT YOURSELF ---
#
# 1. Create a list with duplicate numbers, then convert it to a set
#    to remove duplicates. Convert back to a sorted list.
#
# 2. Create two sets: students_math and students_science.
#    Find: students in BOTH classes, students in math ONLY,
#    students in science ONLY, all students combined.
#
# 3. Write a program that takes a string and finds all unique
#    characters using a set. Example: "banana" -> {'b', 'a', 'n'}
#
# 4. You have a list of email addresses (some duplicated).
#    Use a set to find how many UNIQUE emails there are.
#
# 5. Create a frozenset and try to add an item. What happens?
#    Then use that frozenset as a dictionary key.
