# ============================================
# Level 7 - Challenge 12: Add Type Hints to Existing Functions
# ============================================
# MISSION: Add type hints to all the functions below.
#          The functions work correctly — they just lack type annotations.
#
# Instructions:
# 1. Add parameter type hints and return type hints to each function
# 2. Add type hints to variables where it improves clarity
# 3. Use Optional, Union, or other typing tools where appropriate
# 4. Don't change any logic — only add annotations!
# ============================================

from typing import Optional, Union

# ============================================
# Exercise 1: Simple function
# ============================================

# BEFORE (no hints):
# def calculate_area(length, width):
#     return length * width

# AFTER (with hints):
def calculate_area(length: float, width: float) -> float:
    """Calculate the area of a rectangle."""
    return length * width

print(f"Area: {calculate_area(5.0, 3.0)}")


# ============================================
# Exercise 2: String function
# ============================================

# BEFORE:
# def initials(first_name, last_name):
#     return f"{first_name[0]}.{last_name[0]}."

# AFTER:
def initials(first_name: str, last_name: str) -> str:
    """Get initials from first and last name."""
    return f"{first_name[0]}.{last_name[0]}."

print(f"Initials: {initials('Alice', 'Smith')}")


# ============================================
# Exercise 3: Function with optional parameter
# ============================================

# BEFORE:
# def greet(name, greeting=None):
#     if greeting is None:
#         greeting = "Hello"
#     return f"{greeting}, {name}!"

# AFTER:
def greet(name: str, greeting: Optional[str] = None) -> str:
    """Greet someone with an optional custom greeting."""
    if greeting is None:
        greeting = "Hello"
    return f"{greeting}, {name}!"

print(f"Greet: {greet('Alice')}")
print(f"Greet: {greet('Bob', 'Hey')}")


# ============================================
# Exercise 4: Function returning different types
# ============================================

# BEFORE:
# def safe_divide(a, b):
#     if b == 0:
#         return None
#     return a / b

# AFTER:
def safe_divide(a: float, b: float) -> Optional[float]:
    """Divide a by b, returning None if b is zero."""
    if b == 0:
        return None
    return a / b

print(f"Divide: {safe_divide(10, 3)}")
print(f"Divide by zero: {safe_divide(10, 0)}")


# ============================================
# Exercise 5: Function with list parameter
# ============================================

# BEFORE:
# def average(numbers):
#     if not numbers:
#         return 0.0
#     return sum(numbers) / len(numbers)

# AFTER:
def average(numbers: list[float]) -> float:
    """Calculate the average of a list of numbers."""
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)

print(f"Average: {average([10, 20, 30])}")


# ============================================
# Exercise 6: Function with dict parameter
# ============================================

# BEFORE:
# def get_value(data, key, default=None):
#     return data.get(key, default)

# AFTER:
def get_value(
    data: dict[str, Union[str, int, float]],
    key: str,
    default: Optional[Union[str, int, float]] = None
) -> Optional[Union[str, int, float]]:
    """Safely get a value from a dictionary."""
    return data.get(key, default)

print(f"Get value: {get_value({'name': 'Alice', 'age': 30}, 'name')}")
print(f"Get missing: {get_value({'name': 'Alice'}, 'age', 'N/A')}")


# ============================================
# Exercise 7: Function that returns a tuple
# ============================================

# BEFORE:
# def min_max(numbers):
#     return min(numbers), max(numbers)

# AFTER:
def min_max(numbers: list[float]) -> tuple[float, float]:
    """Return the minimum and maximum of a list."""
    return min(numbers), max(numbers)

low, high = min_max([3, 1, 4, 1, 5, 9, 2, 6])
print(f"Min/Max: {low}, {high}")


# ============================================
# Exercise 8: Class with type hints
# ============================================

# BEFORE:
# class ShoppingCart:
#     def __init__(self):
#         self.items = []
#
#     def add_item(self, name, price, quantity=1):
#         self.items.append({"name": name, "price": price, "qty": quantity})
#
#     def total(self):
#         return sum(item["price"] * item["qty"] for item in self.items)
#
#     def get_item(self, name):
#         for item in self.items:
#             if item["name"] == name:
#                 return item
#         return None

# AFTER:
class ShoppingCart:
    def __init__(self) -> None:
        self.items: list[dict[str, Union[str, float, int]]] = []

    def add_item(self, name: str, price: float, quantity: int = 1) -> None:
        """Add an item to the cart."""
        self.items.append({"name": name, "price": price, "qty": quantity})

    def total(self) -> float:
        """Calculate total price of all items."""
        return sum(
            float(item["price"]) * int(item["qty"])
            for item in self.items
        )

    def get_item(self, name: str) -> Optional[dict[str, Union[str, float, int]]]:
        """Find an item by name. Returns None if not found."""
        for item in self.items:
            if item["name"] == name:
                return item
        return None


# Test the class
cart: ShoppingCart = ShoppingCart()
cart.add_item("Apple", 1.50, 3)
cart.add_item("Bread", 2.99)
cart.add_item("Milk", 3.49, 2)

print(f"\nShopping Cart:")
for item in cart.items:
    print(f"  {item['name']}: ${item['price']} x {item['qty']}")
print(f"Total: ${cart.total():.2f}")

found: Optional[dict] = cart.get_item("Bread")
print(f"Found: {found}")

not_found: Optional[dict] = cart.get_item("Caviar")
print(f"Not found: {not_found}")


# ============================================
# SUMMARY
# ============================================
print("\n" + "=" * 50)
print("All exercises complete!")
print("Type hints added to every function and class.")
print("Run 'mypy challenge_12.py' to verify type correctness!")
print("=" * 50)
