# ============================================
# Level 4 - Challenge 4: Coordinate Tracker
# ============================================
#
# Use tuples to store and work with 2D and 3D coordinates.
# Tuples are perfect for coordinates because coordinates
# shouldn't change once recorded (they're immutable!).
#
# --- TASK 1: Create and Unpack 2D Coordinates ---
# Create three tuples for 2D points:
#   point_a = (3, 5)
#   point_b = (7, 2)
#   point_c = (1, 8)
#
# Unpack each into x and y variables.
# Print each point: "Point A: x=3, y=5"
#
# --- TASK 2: Store in a List and Iterate ---
# Put all three points in a list called "points".
# Use a for loop with unpacking to print each point:
# "Point 1: (3, 5)"
# "Point 2: (7, 2)"
# "Point 3: (1, 8)"
#
# Hint: Use enumerate(points, start=1) and unpack
# the tuple inside the loop.
#
# --- TASK 3: Calculate Distance Between Two Points ---
# The distance between two 2D points is:
#   distance = ((x2-x1)**2 + (y2-y1)**2) ** 0.5
#
# (This is the Pythagorean theorem! a**0.5 is the square root.)
#
# Calculate the distance between point_a and point_b.
# Print: "Distance A to B: X.XX"
#
# --- TASK 4: 3D Coordinates ---
# Create a 3D coordinate:
#   location = (10, 20, 30)
#
# Unpack it into x, y, z.
# Print: "3D Location: x=10, y=20, z=30"
#
# --- TASK 5: Find the Furthest Point from Origin ---
# The origin is (0, 0). Calculate the distance of each
# 2D point from the origin. Print which point is furthest.
#
# Hint: Distance from origin is just: (x**2 + y**2) ** 0.5
# You can use max() with a key, or a loop.
# ============================================

# YOUR CODE HERE (Task 1):



# YOUR CODE HERE (Task 2):



# YOUR CODE HERE (Task 3):



# YOUR CODE HERE (Task 4):



# YOUR CODE HERE (Task 5):



# Expected output example:
# Point A: x=3, y=5
# Point B: x=7, y=2
# Point C: x=1, y=8
#
# All points:
# Point 1: (3, 5)
# Point 2: (7, 2)
# Point 3: (1, 8)
#
# Distance A to B: 5.00
#
# 3D Location: x=10, y=20, z=30
#
# Distances from origin:
#   (3, 5) -> 5.83
#   (7, 2) -> 7.28
#   (1, 8) -> 8.06
# Furthest from origin: (1, 8) at distance 8.06
