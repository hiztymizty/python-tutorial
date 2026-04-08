# ============================================
# Level 5 - Challenge 10: Math + Random Together
# ============================================
# Objective: Use the math and random modules together to build
# a fun geometry quiz game.
# ============================================


# --- TASK 1: Random math quiz ---
# Generate two random numbers (1-20) and a random operation
# (+, -, *). Show the question and correct answer.

# Your code here:


# --- TASK 2: Random circle calculator ---
# Generate a random radius (1-20), then calculate and display:
# - Area (pi * r^2)
# - Circumference (2 * pi * r)
# - Diameter (2 * r)
# Round all results to 2 decimal places.

# Your code here:


# --- TASK 3: Pythagorean theorem quiz ---
# Generate two random sides of a right triangle (1-15).
# Calculate the hypotenuse. Display the triangle dimensions.

# Your code here:


# --- TASK 4: Dice probability ---
# Simulate rolling two dice 1000 times.
# Count how many times the sum equals 7.
# Compare to the theoretical probability (6/36 = 16.67%).

# Your code here:


# --- TASK 5: Random geometry quiz game ---
# Create a function that:
# 1. Randomly picks a shape (circle, rectangle, triangle)
# 2. Generates random dimensions
# 3. Asks the user to calculate the area (or calculates it for them)
# 4. Shows the answer with the formula used

# Your code here:


# ============================================
# SOLUTIONS
# ============================================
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

import math
import random

print("=== Challenge 10 Solutions ===\n")

# TASK 1:
print("--- Task 1: Random math quiz ---")

for i in range(5):
    a = random.randint(1, 20)
    b = random.randint(1, 20)
    operation = random.choice(["+", "-", "*"])

    if operation == "+":
        answer = a + b
    elif operation == "-":
        answer = a - b
    else:
        answer = a * b

    print(f"  Q{i+1}: {a} {operation} {b} = {answer}")


# TASK 2:
print("\n--- Task 2: Random circle calculator ---")

for i in range(3):
    radius = random.randint(1, 20)
    area = math.pi * radius ** 2
    circumference = 2 * math.pi * radius
    diameter = 2 * radius

    print(f"  Circle {i+1} (radius = {radius}):")
    print(f"    Area:          {area:.2f}")
    print(f"    Circumference: {circumference:.2f}")
    print(f"    Diameter:      {diameter}")


# TASK 3:
print("\n--- Task 3: Pythagorean theorem ---")

for i in range(3):
    side_a = random.randint(1, 15)
    side_b = random.randint(1, 15)
    hypotenuse = math.sqrt(side_a**2 + side_b**2)

    print(f"  Triangle {i+1}:")
    print(f"    Side A: {side_a}")
    print(f"    Side B: {side_b}")
    print(f"    Hypotenuse: {hypotenuse:.2f}")


# TASK 4:
print("\n--- Task 4: Dice probability (sum of 7) ---")

rolls = 1000
sevens = 0

for _ in range(rolls):
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    if die1 + die2 == 7:
        sevens += 1

actual_pct = (sevens / rolls) * 100
theoretical_pct = (6 / 36) * 100

print(f"  Rolled two dice {rolls} times.")
print(f"  Times sum was 7: {sevens}")
print(f"  Actual probability:      {actual_pct:.2f}%")
print(f"  Theoretical probability: {theoretical_pct:.2f}%")
print(f"  Difference:              {abs(actual_pct - theoretical_pct):.2f}%")


# TASK 5:
print("\n--- Task 5: Random geometry quiz ---")

def geometry_quiz():
    """Generate a random shape with dimensions and show the area calculation."""
    shape = random.choice(["circle", "rectangle", "triangle"])

    if shape == "circle":
        radius = random.randint(1, 15)
        area = math.pi * radius ** 2
        print(f"  Shape: Circle")
        print(f"  Radius: {radius}")
        print(f"  Formula: pi * r^2 = pi * {radius}^2")
        print(f"  Area: {area:.2f}")

    elif shape == "rectangle":
        width = random.randint(1, 20)
        height = random.randint(1, 20)
        area = width * height
        print(f"  Shape: Rectangle")
        print(f"  Width: {width}, Height: {height}")
        print(f"  Formula: width * height = {width} * {height}")
        print(f"  Area: {area}")

    elif shape == "triangle":
        base = random.randint(1, 20)
        height = random.randint(1, 20)
        area = 0.5 * base * height
        print(f"  Shape: Triangle")
        print(f"  Base: {base}, Height: {height}")
        print(f"  Formula: 0.5 * base * height = 0.5 * {base} * {height}")
        print(f"  Area: {area}")

    return area

# Run the quiz 3 times
for i in range(3):
    print(f"\n  --- Quiz Round {i + 1} ---")
    geometry_quiz()
