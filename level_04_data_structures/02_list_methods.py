# ============================================
# Level 4 - Lesson 2: List Methods
# ============================================
# Real-life analogy: If a list is a row of lockers, then
# methods are the TOOLS the janitor uses to manage them:
# a tool to add a new locker at the end, one to insert a
# locker in the middle, one to remove a locker, one to
# rearrange all lockers alphabetically, etc.
#
# What you'll learn:
# - .append() -- add to end
# - .insert(index, item) -- add at specific position
# - .remove(item) -- remove by value
# - .pop() and .pop(index) -- remove and return
# - .sort() and .reverse()
# - .extend() -- merge lists
# - .index() and .count()
# - .copy() -- why it matters (reference vs copy)
# - sorted() vs .sort() (new list vs in-place)
# ============================================


# --- THE CODE ---

# Let's start with a simple to-do list
tasks = ["buy groceries", "clean house", "pay bills"]
print("Starting tasks:", tasks)


# ---- .append() -- add ONE item to the END ----
tasks.append("walk the dog")
print("\nAfter append('walk the dog'):", tasks)
# Result: ["buy groceries", "clean house", "pay bills", "walk the dog"]


# ---- .insert(index, item) -- add at a SPECIFIC position ----
# Everything after that position shifts to the right.
tasks.insert(1, "exercise")
print("After insert(1, 'exercise'):", tasks)
# "exercise" is now at index 1, "clean house" moved to index 2


# ---- .remove(item) -- remove the FIRST occurrence of a value ----
tasks.remove("clean house")
print("After remove('clean house'):", tasks)
# "clean house" is gone. Other items shift to fill the gap.

# WARNING: If the item isn't in the list, you get a ValueError!
# tasks.remove("fly to moon")  # <-- This would crash!


# ---- .pop() -- remove and RETURN the last item ----
last_task = tasks.pop()
print("\nPopped (last item):", last_task)
print("Tasks after pop():", tasks)

# .pop(index) -- remove and return item at a specific index
first_task = tasks.pop(0)
print("Popped (index 0):", first_task)
print("Tasks after pop(0):", tasks)


# ---- .sort() -- sort the list IN PLACE (modifies the original) ----
numbers = [42, 8, 15, 23, 4, 16]
print("\n--- Sorting ---")
print("Before sort:", numbers)
numbers.sort()
print("After sort():", numbers)   # [4, 8, 15, 16, 23, 42]

# Sort in reverse order
numbers.sort(reverse=True)
print("After sort(reverse=True):", numbers)  # [42, 23, 16, 15, 8, 4]

# Sorting strings (alphabetical order)
names = ["Charlie", "Alice", "Bob", "Diana"]
names.sort()
print("Sorted names:", names)   # ["Alice", "Bob", "Charlie", "Diana"]


# ---- .reverse() -- reverse the list IN PLACE ----
names.reverse()
print("Reversed names:", names)  # ["Diana", "Charlie", "Bob", "Alice"]


# ---- .extend() -- merge another list onto the end ----
print("\n--- Extending ---")
list_a = [1, 2, 3]
list_b = [4, 5, 6]
list_a.extend(list_b)
print("After list_a.extend(list_b):", list_a)  # [1, 2, 3, 4, 5, 6]
print("list_b is unchanged:", list_b)           # [4, 5, 6]

# You can also use + to combine lists (creates a NEW list)
combined = [1, 2] + [3, 4]
print("Combined with +:", combined)  # [1, 2, 3, 4]


# ---- .index(item) -- find the INDEX of the first occurrence ----
print("\n--- Finding items ---")
colors = ["red", "green", "blue", "green", "yellow"]
print("Index of 'blue':", colors.index("blue"))     # 2
print("Index of 'green':", colors.index("green"))    # 1 (first one!)

# WARNING: If the item isn't found, you get a ValueError!
# colors.index("purple")  # <-- This would crash!

# Safe way: check first with "in"
if "purple" in colors:
    print(colors.index("purple"))
else:
    print("'purple' is not in the list")


# ---- .count(item) -- count how many times an item appears ----
print("How many 'green'?", colors.count("green"))    # 2
print("How many 'red'?", colors.count("red"))         # 1
print("How many 'purple'?", colors.count("purple"))   # 0


# ---- .copy() -- make a REAL copy of a list ----
# This is one of the trickiest things for beginners!

print("\n--- Copy vs Reference ---")

# WITHOUT copy -- both names point to the SAME list!
original = [1, 2, 3]
not_a_copy = original          # This does NOT copy! It's just another name.
not_a_copy.append(4)
print("original:", original)           # [1, 2, 3, 4] -- CHANGED!
print("not_a_copy:", not_a_copy)       # [1, 2, 3, 4]
print("Are they the same object?", original is not_a_copy)  # True

# WITH .copy() -- creates a separate, independent list
original2 = [1, 2, 3]
real_copy = original2.copy()
real_copy.append(4)
print("\noriginal2:", original2)        # [1, 2, 3] -- unchanged!
print("real_copy:", real_copy)          # [1, 2, 3, 4]
print("Are they the same object?", original2 is real_copy)  # False

# You can also copy with slicing: copy = original[:]


# ---- sorted() vs .sort() ----
# .sort()   -- changes the list itself, returns None
# sorted()  -- returns a NEW sorted list, original unchanged

print("\n--- sorted() vs .sort() ---")
scores = [88, 45, 92, 73, 61]
print("Original scores:", scores)

# sorted() creates a NEW list
sorted_scores = sorted(scores)
print("sorted(scores):", sorted_scores)   # [45, 61, 73, 88, 92]
print("Original scores:", scores)          # [88, 45, 92, 73, 61] -- unchanged!

# .sort() modifies the original
scores.sort()
print("After scores.sort():", scores)      # [45, 61, 73, 88, 92] -- changed!

# sorted() also works on things that aren't lists
sorted_string = sorted("python")
print("sorted('python'):", sorted_string)  # ['h', 'n', 'o', 'p', 't', 'y']


# --- WHAT JUST HAPPENED? ---
#
# 1. .append(item) adds one item to the end of the list.
#    Like putting a new book on the right end of a shelf.
#
# 2. .insert(index, item) puts an item at a specific position.
#    Like squeezing a book between two others on a shelf.
#    Everything after it shifts one spot to the right.
#
# 3. .remove(item) finds and removes the first matching item.
#    It searches by VALUE, not by position.
#    Crashes with ValueError if the item isn't there!
#
# 4. .pop() removes and gives you back the last item.
#    .pop(index) does the same for any position.
#    Useful when you need the item you're removing.
#
# 5. .sort() rearranges the list in order (alphabetical or numerical).
#    It changes the list itself -- there's no going back!
#    Use reverse=True for descending order.
#
# 6. .reverse() flips the list end-to-end.
#
# 7. .extend(other_list) glues another list onto the end.
#    Different from .append() which would add the list AS one item.
#
# 8. .index(item) tells you WHERE an item is (its index number).
#    .count(item) tells you HOW MANY times it appears.
#
# 9. .copy() creates a TRUE independent copy.
#    Without it, two variables point to the SAME list.
#    This is one of the most common beginner bugs!
#
# 10. sorted() vs .sort():
#     sorted() = safe, returns new list, original untouched
#     .sort()  = faster, modifies original, returns None


# --- KEY TAKEAWAYS ---
#
# 1. append() adds to end, insert() adds at a specific index.
# 2. remove() finds by value, pop() removes by index (and returns it).
# 3. sort() changes the original list; sorted() creates a new one.
# 4. ALWAYS use .copy() when you want an independent copy of a list.
#    Simple assignment (b = a) does NOT copy -- both names share the same list.
# 5. Check with "in" before using .remove() or .index() to avoid crashes.
# 6. extend() merges lists; append() would nest a list inside a list.


# --- TRY IT YOURSELF ---
#
# 1. Create a list of 5 numbers. Use .append() to add a 6th.
#    Use .insert() to add a number at index 2.
#    Use .pop() to remove and print the last number.
#
# 2. Create a list: ["banana", "apple", "cherry", "apple", "date"]
#    - Count how many times "apple" appears.
#    - Find the index of "cherry".
#    - Remove the first "apple".
#    - Sort the list alphabetically.
#
# 3. Create two lists and merge them using .extend().
#    Then try merging with the + operator. What's the difference?
#
# 4. Demonstrate the copy bug:
#    a = [1, 2, 3]
#    b = a            # NOT a copy!
#    b.append(99)
#    print(a)         # What happens?
#    Now fix it using .copy().
#
# 5. Use sorted() on a list of names, then confirm the original
#    list is unchanged. Then use .sort() and confirm it changed.
