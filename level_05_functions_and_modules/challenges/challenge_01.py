# ============================================
# Level 5 - Challenge 1: Built-in Functions
# ============================================
# Objective: Identify and use Python's built-in functions.
#
# Python comes with many functions already built in -- you don't
# need to import anything to use them. Let's explore!
# ============================================


# --- TASK 1: Identify the built-in ---
# Which of these are built-in Python functions? (Answer in comments)
# print, sqrt, len, input, math.pi, max, min, randint, sum, type, abs

# Your answer:
# Built-in: _______________________________________________
# NOT built-in: ____________________________________________


# --- TASK 2: Use len(), max(), min(), sum() ---
# Given this list of temperatures (in Fahrenheit):
temperatures = [72, 85, 91, 68, 77, 95, 62, 88, 73, 80]

# Use built-in functions to find:
# a) How many temperatures are in the list
count = None  # Replace None with your code

# b) The highest temperature
highest = None  # Replace None

# c) The lowest temperature
lowest = None  # Replace None

# d) The total of all temperatures
total = None  # Replace None

# e) The average temperature (total / count)
average = None  # Replace None

# Print your results:
# print(f"Count: {count}")
# print(f"Highest: {highest}F")
# print(f"Lowest: {lowest}F")
# print(f"Total: {total}F")
# print(f"Average: {average:.1f}F")


# --- TASK 3: Use type() and isinstance() ---
# For each variable below, print its type using type():
mystery_a = 42
mystery_b = 3.14
mystery_c = "hello"
mystery_d = [1, 2, 3]
mystery_e = True

# Example: print(f"mystery_a is a {type(mystery_a)}")
# Your code here:


# --- TASK 4: Use sorted() and reversed() ---
names = ["Charlie", "Alice", "Eve", "Bob", "Diana"]

# a) Print the names sorted alphabetically
# b) Print the names sorted in REVERSE alphabetical order
# c) Print the names sorted by length (shortest first)
#    (Hint: sorted(names, key=len))

# Your code here:


# --- TASK 5: Use abs(), round(), and pow() ---
# a) Find the absolute value of -42
# b) Round 3.14159 to 2 decimal places
# c) Calculate 2 to the power of 8 using pow()

# Your code here:


# --- TASK 6: Combine built-in functions ---
# Given a sentence, use built-in functions to find:
sentence = "The quick brown fox jumps over the lazy dog"

# a) How many characters (len)
# b) How many words (split + len)
# c) The longest word (max with key=len)
# d) The shortest word (min with key=len)
# e) All words sorted alphabetically (sorted on the split list)

# Your code here:


# ============================================
# SOLUTIONS (try yourself first!)
# ============================================
# Scroll down for solutions...
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#

# --- SOLUTIONS ---

print("=== Challenge 1 Solutions ===\n")

# TASK 1:
print("--- Task 1: Identifying built-ins ---")
print("Built-in: print, len, input, max, min, sum, type, abs")
print("NOT built-in: sqrt (math module), math.pi (math module), randint (random module)")

# TASK 2:
print("\n--- Task 2: Temperature stats ---")
temperatures = [72, 85, 91, 68, 77, 95, 62, 88, 73, 80]
count = len(temperatures)
highest = max(temperatures)
lowest = min(temperatures)
total = sum(temperatures)
average = total / count
print(f"Count: {count}")
print(f"Highest: {highest}F")
print(f"Lowest: {lowest}F")
print(f"Total: {total}F")
print(f"Average: {average:.1f}F")

# TASK 3:
print("\n--- Task 3: Types ---")
print(f"mystery_a (42) is a {type(mystery_a).__name__}")
print(f"mystery_b (3.14) is a {type(mystery_b).__name__}")
print(f"mystery_c ('hello') is a {type(mystery_c).__name__}")
print(f"mystery_d ([1,2,3]) is a {type(mystery_d).__name__}")
print(f"mystery_e (True) is a {type(mystery_e).__name__}")

# TASK 4:
print("\n--- Task 4: Sorting ---")
names = ["Charlie", "Alice", "Eve", "Bob", "Diana"]
print(f"Alphabetical:      {sorted(names)}")
print(f"Reverse alpha:     {sorted(names, reverse=True)}")
print(f"By length:         {sorted(names, key=len)}")

# TASK 5:
print("\n--- Task 5: abs, round, pow ---")
print(f"abs(-42) = {abs(-42)}")
print(f"round(3.14159, 2) = {round(3.14159, 2)}")
print(f"pow(2, 8) = {pow(2, 8)}")

# TASK 6:
print("\n--- Task 6: Sentence analysis ---")
sentence = "The quick brown fox jumps over the lazy dog"
words = sentence.split()
print(f"Sentence: '{sentence}'")
print(f"Characters: {len(sentence)}")
print(f"Words: {len(words)}")
print(f"Longest word: {max(words, key=len)}")
print(f"Shortest word: {min(words, key=len)}")
print(f"Sorted words: {sorted(words, key=str.lower)}")
