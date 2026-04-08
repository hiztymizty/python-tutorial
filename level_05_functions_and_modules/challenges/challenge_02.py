# ============================================
# Level 5 - Challenge 2: Writing Functions
# ============================================
# Objective: Write functions for greeting and area calculation.
#
# Practice defining your own functions with def, parameters,
# and meaningful names.
# ============================================


# --- TASK 1: Greeting functions ---
# Write a function called "greet" that takes a name and returns
# a greeting string like "Hello, Alice! Welcome!"

# Your code here:
# def greet(name):
#     ...


# --- TASK 2: Personalized greeting ---
# Write a function called "greet_with_time" that takes a name and
# a time of day ("morning", "afternoon", "evening") and returns:
#   "Good morning, Alice!"  or  "Good afternoon, Bob!"

# Your code here:


# --- TASK 3: Area of a rectangle ---
# Write a function called "rectangle_area" that takes width and
# height and returns the area.

# Your code here:


# --- TASK 4: Area of a circle ---
# Write a function called "circle_area" that takes a radius and
# returns the area. Use 3.14159 for pi.

# Your code here:


# --- TASK 5: Area of a triangle ---
# Write a function called "triangle_area" that takes base and
# height and returns the area. (Formula: 0.5 * base * height)

# Your code here:


# --- TASK 6: Bring it all together ---
# Write a function called "shape_area" that takes a shape name
# and the needed dimensions, and returns the area.
# Supported shapes: "rectangle", "circle", "triangle"
#
# Examples:
#   shape_area("rectangle", width=5, height=3) -> 15
#   shape_area("circle", radius=4) -> 50.26...
#   shape_area("triangle", base=6, height=4) -> 12.0

# Your code here:


# --- TASK 7: Test your functions ---
# Call each function and print the results.
# Example:
#   print(greet("Alice"))
#   print(rectangle_area(5, 3))


# ============================================
# SOLUTIONS (try yourself first!)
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
#

# --- SOLUTIONS ---

print("=== Challenge 2 Solutions ===\n")

# TASK 1:
def greet(name):
    return f"Hello, {name}! Welcome!"

# TASK 2:
def greet_with_time(name, time_of_day):
    return f"Good {time_of_day}, {name}!"

# TASK 3:
def rectangle_area(width, height):
    return width * height

# TASK 4:
def circle_area(radius):
    pi = 3.14159
    return pi * radius ** 2

# TASK 5:
def triangle_area(base, height):
    return 0.5 * base * height

# TASK 6:
def shape_area(shape, **dimensions):
    if shape == "rectangle":
        return rectangle_area(dimensions["width"], dimensions["height"])
    elif shape == "circle":
        return circle_area(dimensions["radius"])
    elif shape == "triangle":
        return triangle_area(dimensions["base"], dimensions["height"])
    else:
        return f"Unknown shape: {shape}"

# TASK 7: Testing
print("--- Task 1: greet ---")
print(greet("Alice"))
print(greet("Bob"))

print("\n--- Task 2: greet_with_time ---")
print(greet_with_time("Alice", "morning"))
print(greet_with_time("Bob", "afternoon"))
print(greet_with_time("Charlie", "evening"))

print("\n--- Task 3: rectangle_area ---")
print(f"Rectangle 5x3: {rectangle_area(5, 3)}")
print(f"Rectangle 10x7: {rectangle_area(10, 7)}")

print("\n--- Task 4: circle_area ---")
print(f"Circle radius 4: {circle_area(4):.2f}")
print(f"Circle radius 10: {circle_area(10):.2f}")

print("\n--- Task 5: triangle_area ---")
print(f"Triangle base=6, height=4: {triangle_area(6, 4)}")
print(f"Triangle base=10, height=5: {triangle_area(10, 5)}")

print("\n--- Task 6: shape_area ---")
print(f"shape_area('rectangle', width=5, height=3) = {shape_area('rectangle', width=5, height=3)}")
print(f"shape_area('circle', radius=4) = {shape_area('circle', radius=4):.2f}")
print(f"shape_area('triangle', base=6, height=4) = {shape_area('triangle', base=6, height=4)}")
