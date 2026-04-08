# ============================================
# Level 6 - Challenge 8: Shapes with area() -- Polymorphism
# ============================================
# Task:
# Create a Shape base class with:
#   - name attribute
#   - area() method that returns 0
#   - perimeter() method that returns 0
#   - describe() method that prints name, area, perimeter
#
# Create at least 4 child classes:
#   - Rectangle (width, height)
#   - Circle (radius)
#   - Triangle (base, height, side_a, side_b, side_c)
#   - Square (side) -- hint: inherits from Rectangle!
#
# Write a function total_area(shapes) that calculates the
# combined area of a list of shapes (polymorphism!).
#
# Write a function largest_shape(shapes) that returns the
# shape with the biggest area.
# ============================================

# YOUR CODE HERE:


# ============================================
# SOLUTION (try it yourself first!)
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

import math


class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        return 0

    def perimeter(self):
        return 0

    def describe(self):
        print(f"  {self.name}:")
        print(f"    Area: {self.area():.2f}")
        print(f"    Perimeter: {self.perimeter():.2f}")

    def __str__(self):
        return f"{self.name} (area={self.area():.2f})"

    def __repr__(self):
        return f"{self.__class__.__name__}({self.name})"


class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__(f"Rectangle({width}x{height})")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Circle(Shape):
    def __init__(self, radius):
        super().__init__(f"Circle(r={radius})")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Triangle(Shape):
    def __init__(self, base, height, side_a=None, side_b=None, side_c=None):
        super().__init__(f"Triangle(base={base}, h={height})")
        self.base = base
        self.height = height
        # If sides aren't given, estimate (for perimeter)
        self.side_a = side_a if side_a else base
        self.side_b = side_b if side_b else base
        self.side_c = side_c if side_c else base

    def area(self):
        return 0.5 * self.base * self.height

    def perimeter(self):
        return self.side_a + self.side_b + self.side_c


class Square(Rectangle):
    """A Square IS A Rectangle with equal sides!"""
    def __init__(self, side):
        super().__init__(side, side)
        self.name = f"Square({side}x{side})"  # Override the name


# Polymorphic functions
def total_area(shapes):
    """Calculate combined area of all shapes."""
    return sum(shape.area() for shape in shapes)


def largest_shape(shapes):
    """Find the shape with the biggest area."""
    return max(shapes, key=lambda s: s.area())


def smallest_shape(shapes):
    """Find the shape with the smallest area."""
    return min(shapes, key=lambda s: s.area())


# --- Test it! ---
print("=== Creating Shapes ===")
shapes = [
    Rectangle(5, 3),
    Rectangle(10, 2),
    Circle(4),
    Circle(1),
    Triangle(6, 8, 6, 8, 10),
    Square(5),
]

print("\n=== Describing All Shapes ===")
for shape in shapes:
    shape.describe()
    print()

print("=== Polymorphic Functions ===")
print(f"  Total area: {total_area(shapes):.2f}")
print(f"  Largest: {largest_shape(shapes)}")
print(f"  Smallest: {smallest_shape(shapes)}")

# Show that Square is also a Rectangle
print("\n=== Square IS A Rectangle ===")
sq = Square(7)
print(f"  {sq.name}")
print(f"  Is Square a Rectangle? {isinstance(sq, Rectangle)}")
print(f"  Is Square a Shape? {isinstance(sq, Shape)}")
print(f"  Area: {sq.area():.2f}")
print(f"  Perimeter: {sq.perimeter():.2f}")

# Sort shapes by area (polymorphism with sorted)
print("\n=== Shapes Sorted by Area ===")
sorted_shapes = sorted(shapes, key=lambda s: s.area())
for shape in sorted_shapes:
    print(f"  {shape}")
