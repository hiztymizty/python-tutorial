# ============================================
# Level 3 - Lesson 9: Nested Loops
# ============================================
# Real-life analogy: Think of a clock.
# The HOUR hand goes around once (outer loop: 1 to 12).
# For EACH hour, the MINUTE hand goes around 60 times (inner loop: 0 to 59).
# The minute hand completes its FULL cycle before the hour hand moves.
# That's nested loops: an inner loop runs COMPLETELY for each step of the outer.
#
# What you'll learn:
# - A loop inside another loop
# - How nested loops execute step by step
# - Printing patterns (rectangles, triangles)
# - Multiplication table
# - Practical examples
# ============================================


# --- THE CODE ---

# ---- Basic nested loop ----
print("--- Basic nested loop ---")

for outer in range(1, 4):       # Outer loop: runs 3 times (1, 2, 3)
    for inner in range(1, 4):   # Inner loop: runs 3 times FOR EACH outer
        print(f"  outer={outer}, inner={inner}")
    print("  --- inner loop finished ---")

# The inner loop runs COMPLETELY (1, 2, 3) before the outer loop moves on.
# Total iterations: 3 (outer) x 3 (inner) = 9


# ---- How it executes step by step ----
print("\n--- Step by step execution ---")
print("""
  outer=1 -> inner runs: 1, 2, 3 (inner finishes)
  outer=2 -> inner runs: 1, 2, 3 (inner finishes)
  outer=3 -> inner runs: 1, 2, 3 (inner finishes)
  Total: 9 iterations
""")


# ---- Printing a rectangle of stars ----
print("--- Rectangle of stars (4 wide x 3 tall) ---")

rows = 3
cols = 4

for row in range(rows):
    for col in range(cols):
        print("* ", end="")  # Print star WITHOUT going to next line
    print()  # After each row, go to a new line

# How it works:
# Row 0: print * * * * then newline
# Row 1: print * * * * then newline
# Row 2: print * * * * then newline


# ---- Printing a right triangle ----
print("\n--- Right triangle of stars ---")

height = 5

for row in range(1, height + 1):
    for col in range(row):  # Each row prints 'row' number of stars
        print("* ", end="")
    print()

# Row 1: 1 star   -> *
# Row 2: 2 stars  -> * *
# Row 3: 3 stars  -> * * *
# Row 4: 4 stars  -> * * * *
# Row 5: 5 stars  -> * * * * *


# ---- Inverted triangle ----
print("\n--- Inverted triangle ---")

height = 5

for row in range(height, 0, -1):
    for col in range(row):
        print("* ", end="")
    print()

# Row 5: 5 stars  -> * * * * *
# Row 4: 4 stars  -> * * * *
# Row 3: 3 stars  -> * * *
# Row 2: 2 stars  -> * *
# Row 1: 1 star   -> *


# ---- Number triangle ----
print("\n--- Number triangle ---")

for row in range(1, 6):
    for col in range(1, row + 1):
        print(col, end=" ")
    print()

# Output:
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5


# ---- Multiplication table ----
print("\n--- Multiplication Table (1-5) ---")

# Print header
print("  X |", end="")
for i in range(1, 6):
    print(f"  {i}", end="")
print()
print("  --+-" + "---" * 5)

# Print table body
for row in range(1, 6):
    print(f"  {row} |", end="")
    for col in range(1, 6):
        product = row * col
        print(f"{product:3}", end="")  # :3 pads the number to 3 characters wide
    print()


# ---- Full 10x10 multiplication table ----
print("\n--- Full Multiplication Table (1-10) ---")

# Header
print("    X |", end="")
for i in range(1, 11):
    print(f"{i:4}", end="")
print()
print("    --+" + "----" * 10)

# Body
for row in range(1, 11):
    print(f"   {row:2} |", end="")
    for col in range(1, 11):
        print(f"{row * col:4}", end="")
    print()


# ---- Nested loops with lists ----
print("\n--- Combining lists ---")

colors = ["red", "blue", "green"]
sizes = ["S", "M", "L"]

print("All shirt combinations:")
for color in colors:
    for size in sizes:
        print(f"  {color} - {size}")

# Total combinations: 3 colors x 3 sizes = 9


# ---- Nested loops with lists (finding pairs) ----
print("\n--- Finding pairs that sum to 10 ---")

numbers = [1, 3, 5, 7, 9, 2, 8, 4, 6]

print("Pairs that add up to 10:")
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):  # Start from i+1 to avoid duplicates
        if numbers[i] + numbers[j] == 10:
            print(f"  {numbers[i]} + {numbers[j]} = 10")


# ---- Breaking out of nested loops ----
print("\n--- Breaking out of nested loops ---")

# 'break' only breaks out of the INNERMOST loop!

for i in range(3):
    print(f"  Outer: {i}")
    for j in range(5):
        if j == 2:
            print(f"    Breaking inner loop at j={j}")
            break  # Only breaks the INNER loop!
        print(f"    Inner: {j}")
    # Outer loop continues!

# To break out of BOTH loops, use a flag variable:
print("\n--- Breaking both loops with a flag ---")

found = False
for row in range(5):
    for col in range(5):
        if row == 2 and col == 3:
            print(f"  Found target at row={row}, col={col}!")
            found = True
            break  # Break inner loop
    if found:
        break  # Break outer loop too!


# ---- Practical example: Seating chart ----
print("\n--- Seating Chart ---")

rows_count = 3
seats_per_row = 5

print("Theater Seating:")
for row in range(1, rows_count + 1):
    row_letter = chr(64 + row)  # A=65 in ASCII, so 64+1=A, 64+2=B, etc.
    for seat in range(1, seats_per_row + 1):
        print(f"  [{row_letter}{seat}]", end="")
    print()


# ---- Practical example: Simple grid/board game ----
print("\n--- Tic-Tac-Toe Board ---")

board = [
    ["X", "O", "X"],
    ["O", "X", " "],
    [" ", "O", "X"]
]

for row in range(3):
    for col in range(3):
        print(f" {board[row][col]} ", end="")
        if col < 2:
            print("|", end="")
    print()
    if row < 2:
        print("---+---+---")


# ---- Pyramid pattern (centered) ----
print("\n--- Centered Pyramid ---")

height = 5

for row in range(1, height + 1):
    # Print spaces for centering
    for space in range(height - row):
        print(" ", end="")
    # Print stars
    for star in range(2 * row - 1):
        print("*", end="")
    print()


# --- WHAT JUST HAPPENED? ---
# A nested loop is simply a loop inside another loop.
#
# Execution flow:
# 1. Outer loop starts its first iteration
# 2. Inner loop runs ALL its iterations (start to finish)
# 3. Outer loop moves to its next iteration
# 4. Inner loop runs ALL its iterations again (start to finish)
# 5. Repeat until the outer loop is done
#
# Total iterations = outer_count x inner_count
# For range(3) inside range(4): 4 x 3 = 12 total iterations


# --- KEY TAKEAWAYS ---
# 1. Nested loops = a loop inside a loop
# 2. The inner loop completes ALL iterations for EACH outer iteration
# 3. Total iterations = outer iterations x inner iterations
# 4. Great for: grids, tables, pattern printing, combining lists
# 5. 'break' only exits the INNERMOST loop -- use a flag for both
# 6. Be careful with large nested loops (100 x 100 = 10,000 iterations!)
# 7. Use descriptive variable names: row/col, i/j, color/size


# --- TRY IT YOURSELF ---
# Challenge 1: Print a 5x5 grid of numbers (1-25):
#              1  2  3  4  5
#              6  7  8  9  10
#              ... etc.
#
# Challenge 2: Print a diamond shape made of stars (height 7).
#
# Challenge 3: Create a list of students and a list of subjects.
#              Print every possible student-subject combination.
