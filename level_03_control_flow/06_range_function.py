# ============================================
# Level 3 - Lesson 6: The range() Function
# ============================================
# Real-life analogy: Think of a number dispenser at a deli counter.
# You press a button, and it gives you tickets numbered in a sequence.
# range() is Python's number dispenser -- it generates sequences of
# numbers that you can loop through.
#
# What you'll learn:
# - range(stop) -- count from 0 up to (but not including) stop
# - range(start, stop) -- count from start up to stop
# - range(start, stop, step) -- count with custom steps
# - Counting up and counting down
# - Common patterns with range
# ============================================


# --- THE CODE ---

# ---- range(stop): One argument ----
# Starts at 0, counts up to (but NOT including) stop
print("--- range(stop) ---")

print("range(5) gives:")
for i in range(5):
    print(f"  {i}")
# Output: 0, 1, 2, 3, 4
# That's 5 numbers, starting from 0
# It stops BEFORE reaching 5 (this trips up many beginners!)

print(f"\nrange(3) gives: ", end="")
for i in range(3):
    print(i, end=" ")
print()  # 0 1 2


# ---- range(start, stop): Two arguments ----
# Starts at 'start', counts up to (but NOT including) 'stop'
print("\n--- range(start, stop) ---")

print("range(1, 6) gives:")
for i in range(1, 6):
    print(f"  {i}")
# Output: 1, 2, 3, 4, 5
# Starts at 1, stops BEFORE 6

print("\nrange(5, 11) gives: ", end="")
for i in range(5, 11):
    print(i, end=" ")
print()  # 5 6 7 8 9 10

# Useful for counting from 1 instead of 0:
print("\nCounting from 1 to 5:")
for i in range(1, 6):
    print(f"  Item #{i}")


# ---- range(start, stop, step): Three arguments ----
# Starts at 'start', counts by 'step', stops before 'stop'
print("\n--- range(start, stop, step) ---")

# Count by 2s:
print("Counting by 2s (range(0, 11, 2)):")
for i in range(0, 11, 2):
    print(f"  {i}")
# Output: 0, 2, 4, 6, 8, 10

# Count by 5s:
print("\nCounting by 5s (range(0, 51, 5)):")
for i in range(0, 51, 5):
    print(f"  {i}", end="")
print()
# Output: 0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50

# Count by 10s:
print("\nCounting by 10s (range(10, 101, 10)):")
for i in range(10, 101, 10):
    print(f"  {i}", end="")
print()
# Output: 10, 20, 30, 40, 50, 60, 70, 80, 90, 100


# ---- Counting DOWN (negative step) ----
print("\n--- Counting down ---")

# Use a NEGATIVE step to count backwards:
print("Countdown (range(10, 0, -1)):")
for i in range(10, 0, -1):
    print(f"  {i}...")
print("  Liftoff!")

# Count down by 2s:
print("\nCounting down by 2s (range(20, 0, -2)):")
for i in range(20, 0, -2):
    print(f"  {i}", end="")
print()
# Output: 20, 18, 16, 14, 12, 10, 8, 6, 4, 2

# Count down by 5s:
print("\nrange(50, 0, -5): ", end="")
for i in range(50, 0, -5):
    print(i, end=" ")
print()


# ---- Converting range to a list ----
print("\n--- range as a list ---")

# range() doesn't create the numbers all at once.
# It generates them one at a time (memory efficient!).
# But you can convert it to a list to see all numbers:

numbers = list(range(5))
print(f"list(range(5)) = {numbers}")           # [0, 1, 2, 3, 4]

numbers = list(range(1, 6))
print(f"list(range(1, 6)) = {numbers}")        # [1, 2, 3, 4, 5]

numbers = list(range(0, 20, 3))
print(f"list(range(0, 20, 3)) = {numbers}")    # [0, 3, 6, 9, 12, 15, 18]

numbers = list(range(10, 0, -1))
print(f"list(range(10, 0, -1)) = {numbers}")   # [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]


# ---- Common patterns with range ----

# Pattern 1: Repeat something N times
print("\n--- Pattern: Repeat N times ---")
for i in range(3):
    print("Hip hip hooray!")

# Pattern 2: Access list items by index
print("\n--- Pattern: Access by index ---")
colors = ["red", "green", "blue", "yellow"]

for i in range(len(colors)):
    print(f"  Index {i}: {colors[i]}")
# len(colors) = 4, so range(4) gives 0, 1, 2, 3

# Pattern 3: Generate a numbered list
print("\n--- Pattern: Numbered list ---")
tasks = ["Buy groceries", "Clean house", "Walk the dog", "Cook dinner"]

for i in range(len(tasks)):
    print(f"  {i + 1}. {tasks[i]}")

# Pattern 4: Generate even numbers
print("\n--- Pattern: Even numbers ---")
even_numbers = list(range(2, 21, 2))
print(f"Even numbers 2-20: {even_numbers}")

# Pattern 5: Generate odd numbers
odd_numbers = list(range(1, 21, 2))
print(f"Odd numbers 1-19: {odd_numbers}")


# ---- Practical examples ----

# Example 1: Sum of numbers 1 to 100
print("\n--- Sum of 1 to 100 ---")
total = 0
for i in range(1, 101):
    total += i  # Short for: total = total + i
print(f"Sum of numbers 1 to 100 = {total}")  # 5050 (Gauss would be proud!)

# Example 2: Factorial (5! = 5 x 4 x 3 x 2 x 1)
print("\n--- Factorial ---")
n = 5
factorial = 1
for i in range(1, n + 1):
    factorial *= i  # Short for: factorial = factorial * i
print(f"{n}! = {factorial}")  # 120

# Example 3: FizzBuzz (classic programming exercise!)
print("\n--- FizzBuzz (1-20) ---")
for i in range(1, 21):
    if i % 3 == 0 and i % 5 == 0:
        print(f"  {i}: FizzBuzz")
    elif i % 3 == 0:
        print(f"  {i}: Fizz")
    elif i % 5 == 0:
        print(f"  {i}: Buzz")
    else:
        print(f"  {i}: {i}")


# ---- Empty ranges ----
print("\n--- Empty ranges ---")

# If start >= stop (with positive step), range is empty:
print(f"list(range(5, 5)) = {list(range(5, 5))}")     # [] (empty)
print(f"list(range(10, 5)) = {list(range(10, 5))}")    # [] (empty - can't count up from 10 to 5)
print(f"list(range(5, 2, 1)) = {list(range(5, 2, 1))}")   # [] (empty)
# To count DOWN, you need a NEGATIVE step:
print(f"list(range(10, 5, -1)) = {list(range(10, 5, -1))}")  # [10, 9, 8, 7, 6]


# --- WHAT JUST HAPPENED? ---
# range() is a number generator. It creates sequences of numbers
# that you can loop through without creating a full list in memory.
#
# Three forms:
#   range(5)       -> 0, 1, 2, 3, 4        (start=0, stop=5, step=1)
#   range(2, 7)    -> 2, 3, 4, 5, 6        (start=2, stop=7, step=1)
#   range(1, 10, 2) -> 1, 3, 5, 7, 9       (start=1, stop=10, step=2)
#
# The stop value is NEVER included. Think of it as a fence:
# you can walk up to the fence but never past it.


# --- KEY TAKEAWAYS ---
# 1. range(stop)             -> 0 to stop-1
# 2. range(start, stop)      -> start to stop-1
# 3. range(start, stop, step) -> start to stop-1, jumping by step
# 4. The stop value is NEVER included (it's exclusive)
# 5. Use negative step to count DOWN: range(10, 0, -1)
# 6. range() is memory efficient -- it generates numbers one at a time
# 7. Use list(range(...)) to see all the numbers at once
# 8. len() + range() lets you loop through list indices


# --- TRY IT YOURSELF ---
# Challenge 1: Print all multiples of 7 between 1 and 100.
#
# Challenge 2: Use range() to calculate the sum of all even numbers from 2 to 50.
#
# Challenge 3: Print a countdown from 100 to 0, counting by 10s:
#              100, 90, 80, 70, ... 10, 0
