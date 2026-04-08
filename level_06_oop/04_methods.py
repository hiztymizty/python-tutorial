# ============================================
# Level 6 - Lesson 4: Methods
# ============================================
# Real-life analogy: Think of a TV remote control.
# - Instance methods are like pressing a button that affects
#   YOUR specific TV (change YOUR channel, adjust YOUR volume).
# - Class methods are like calling the manufacturer's help line
#   -- it affects the BRAND, not your specific TV.
# - Static methods are like reading the user manual -- useful
#   info, but it doesn't change any specific TV.
#
# What you'll learn:
# - Instance methods (use self, work on ONE specific object)
# - Calling methods on objects
# - Methods that modify the object's state
# - Class methods (@classmethod, use cls)
# - Static methods (@staticmethod)
# - When to use each type
# ============================================


# --- THE CODE ---

# ---- Instance methods (the most common type) ----
print("=== INSTANCE METHODS ===")
print()

# Instance methods are functions inside a class that use "self".
# They can read and change the object's data.

class TodoList:
    def __init__(self, owner):
        self.owner = owner
        self.tasks = []

    # Instance methods -- they use "self" to access THIS object's data
    def add_task(self, task):
        """Add a task to the list."""
        self.tasks.append({"task": task, "done": False})
        print(f"  Added: '{task}'")

    def complete_task(self, task_name):
        """Mark a task as done."""
        for task in self.tasks:
            if task["task"] == task_name:
                task["done"] = True
                print(f"  Completed: '{task_name}'")
                return
        print(f"  Task '{task_name}' not found!")

    def show_tasks(self):
        """Display all tasks."""
        print(f"\n{self.owner}'s Todo List:")
        if not self.tasks:
            print("  (empty)")
            return
        for task in self.tasks:
            status = "[x]" if task["done"] else "[ ]"
            print(f"  {status} {task['task']}")

    def pending_count(self):
        """Return the number of incomplete tasks."""
        return sum(1 for task in self.tasks if not task["done"])


my_list = TodoList("Alice")
my_list.add_task("Buy groceries")
my_list.add_task("Clean kitchen")
my_list.add_task("Read Python book")
my_list.show_tasks()

print()
my_list.complete_task("Buy groceries")
my_list.show_tasks()
print(f"\nPending tasks: {my_list.pending_count()}")


# ---- Methods that return values vs methods that modify state ----
print()
print()
print("=== RETURN vs MODIFY ===")
print()

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    # This method RETURNS a value (does not change the object)
    def area(self):
        return self.width * self.height

    # This method RETURNS a value
    def perimeter(self):
        return 2 * (self.width + self.height)

    # This method MODIFIES the object
    def scale(self, factor):
        self.width *= factor
        self.height *= factor
        print(f"  Scaled to {self.width} x {self.height}")

    # This method RETURNS a string description
    def describe(self):
        return f"Rectangle({self.width} x {self.height})"


box = Rectangle(5, 3)
print(f"Rectangle: {box.describe()}")
print(f"Area: {box.area()}")            # Returns 15
print(f"Perimeter: {box.perimeter()}")  # Returns 16

box.scale(2)  # MODIFIES the object: width and height double
print(f"After scaling: {box.describe()}")
print(f"New area: {box.area()}")         # Returns 60


# ---- Methods calling other methods ----
print()
print("=== METHODS CALLING OTHER METHODS ===")
print()

class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name, price, quantity=1):
        self.items.append({"name": name, "price": price, "quantity": quantity})
        print(f"  Added {quantity}x {name} (${price:.2f} each)")

    def get_total(self):
        """Calculate total -- this is called by other methods too."""
        total = 0
        for item in self.items:
            total += item["price"] * item["quantity"]
        return total

    def show_receipt(self):
        """This method CALLS get_total() -- methods can call each other!"""
        print("\n  --- Receipt ---")
        for item in self.items:
            subtotal = item["price"] * item["quantity"]
            print(f"  {item['name']} x{item['quantity']}: ${subtotal:.2f}")
        print(f"  ---------------")
        print(f"  TOTAL: ${self.get_total():.2f}")   # Calling another method!

    def can_afford(self, budget):
        """Uses get_total() to check if you're within budget."""
        return self.get_total() <= budget


cart = ShoppingCart()
cart.add_item("Coffee", 4.99, 2)
cart.add_item("Sandwich", 8.50)
cart.add_item("Cookie", 2.25, 3)
cart.show_receipt()

print(f"\n  Can afford with $30 budget? {cart.can_afford(30)}")
print(f"  Can afford with $15 budget? {cart.can_afford(15)}")


# ---- Class methods (@classmethod) ----
print()
print()
print("=== CLASS METHODS ===")
print()

# A class method receives the CLASS (not an instance) as the first argument.
# It uses "cls" instead of "self".
# It can modify class-level attributes and create objects in alternative ways.

class Pizza:
    # Class attribute
    total_pizzas_made = 0

    def __init__(self, size, toppings):
        self.size = size
        self.toppings = toppings
        Pizza.total_pizzas_made += 1

    def describe(self):
        topping_str = ", ".join(self.toppings) if self.toppings else "plain"
        return f'{self.size}" pizza with {topping_str}'

    # Class method -- works with the CLASS, not a specific instance
    @classmethod
    def get_total_made(cls):
        """Return how many pizzas have been made. Uses cls, not self."""
        return cls.total_pizzas_made

    # Class method as an ALTERNATIVE CONSTRUCTOR
    # This is the most common use of @classmethod!
    @classmethod
    def margherita(cls, size):
        """Create a margherita pizza -- a convenient shortcut."""
        return cls(size, ["mozzarella", "tomato", "basil"])

    @classmethod
    def pepperoni(cls, size):
        """Create a pepperoni pizza."""
        return cls(size, ["mozzarella", "pepperoni"])


# Regular creation
custom = Pizza(12, ["mushrooms", "olives", "peppers"])
print(f"Custom: {custom.describe()}")

# Using class method as alternative constructor -- much cleaner!
marg = Pizza.margherita(14)
print(f"Margherita: {marg.describe()}")

pep = Pizza.pepperoni(10)
print(f"Pepperoni: {pep.describe()}")

# Class method accessing class data
print(f"\nTotal pizzas made: {Pizza.get_total_made()}")


# ---- Static methods (@staticmethod) ----
print()
print("=== STATIC METHODS ===")
print()

# A static method doesn't receive self OR cls.
# It's just a regular function that lives inside the class
# because it's related to the class conceptually.
# It can't access or modify instance or class data.

class TemperatureConverter:
    def __init__(self, celsius):
        self.celsius = celsius

    def get_fahrenheit(self):
        """Instance method: converts THIS object's temperature."""
        return self.celsius_to_fahrenheit(self.celsius)

    def describe(self):
        f = self.get_fahrenheit()
        return f"{self.celsius}C = {f}F"

    # Static methods -- utility functions that don't need self or cls
    @staticmethod
    def celsius_to_fahrenheit(c):
        """Convert Celsius to Fahrenheit. Doesn't need any object data."""
        return (c * 9/5) + 32

    @staticmethod
    def fahrenheit_to_celsius(f):
        """Convert Fahrenheit to Celsius. Doesn't need any object data."""
        return (f - 32) * 5/9

    @staticmethod
    def is_freezing(celsius):
        """Check if a temperature is at or below freezing."""
        return celsius <= 0


# Using static methods -- you can call them on the CLASS (no object needed)
print(f"100C in Fahrenheit: {TemperatureConverter.celsius_to_fahrenheit(100)}")
print(f"72F in Celsius: {TemperatureConverter.fahrenheit_to_celsius(72):.1f}")
print(f"Is -5C freezing? {TemperatureConverter.is_freezing(-5)}")

# You can also call them on an instance (but it's the same thing)
temp = TemperatureConverter(37)
print(f"\nBody temperature: {temp.describe()}")


# ---- When to use each type ----
print()
print("=== WHEN TO USE EACH TYPE ===")
print()
print("INSTANCE METHOD (most common):")
print("  - Needs to access or modify THIS object's data (self)")
print("  - Example: cart.add_item(), dog.bark(), account.deposit()")
print()
print("CLASS METHOD (@classmethod):")
print("  - Needs to access or modify class-level data (cls)")
print("  - Alternative constructors (create objects in different ways)")
print("  - Example: Pizza.margherita(), dict.fromkeys()")
print()
print("STATIC METHOD (@staticmethod):")
print("  - Doesn't need self or cls -- just a helper function")
print("  - Logically belongs to the class but doesn't use its data")
print("  - Example: math utilities, validation, conversion")


# ---- One more complete example ----
print()
print()
print("=== COMPLETE EXAMPLE: Employee ===")
print()

class Employee:
    raise_rate = 1.04   # 4% raise (class attribute)
    employee_count = 0

    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary
        Employee.employee_count += 1

    # Instance method
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    # Instance method that modifies state
    def apply_raise(self):
        self.salary = int(self.salary * self.raise_rate)
        print(f"  {self.full_name()} got a raise! New salary: ${self.salary:,}")

    # Class method to change the raise rate for ALL employees
    @classmethod
    def set_raise_rate(cls, rate):
        cls.raise_rate = rate
        print(f"  Company-wide raise rate changed to {rate}")

    # Class method as alternative constructor
    @classmethod
    def from_string(cls, emp_string):
        """Create Employee from a dash-separated string like 'John-Doe-70000'."""
        first, last, salary = emp_string.split("-")
        return cls(first, last, int(salary))

    # Static method
    @staticmethod
    def is_workday(day):
        """Check if a day of the week is a workday (Mon=0, Sun=6)."""
        return day.weekday() < 5  # 0-4 are weekdays


emp1 = Employee("Alice", "Johnson", 90000)
emp2 = Employee.from_string("Bob-Smith-80000")  # Alternative constructor!

print(f"{emp1.full_name()}: ${emp1.salary:,}")
print(f"{emp2.full_name()}: ${emp2.salary:,}")
print()

emp1.apply_raise()
emp2.apply_raise()
print()

Employee.set_raise_rate(1.06)  # 6% raises for everyone now
emp1.apply_raise()
emp2.apply_raise()
print(f"\nTotal employees: {Employee.employee_count}")


# --- WHAT JUST HAPPENED? ---
#
# 1. INSTANCE METHODS use "self" and work on a specific object.
#    cart.add_item("Coffee", 4.99) modifies THAT specific cart.
#    Most methods you write will be instance methods.
#
# 2. Methods can RETURN values (area()) or MODIFY state (scale()).
#    Methods can also CALL other methods using self.other_method().
#
# 3. CLASS METHODS use @classmethod and receive "cls" (the class).
#    Best use: alternative constructors.
#    Pizza.margherita(14) creates a pizza with preset toppings.
#
# 4. STATIC METHODS use @staticmethod and receive neither self nor cls.
#    They are utility functions that belong to the class conceptually.
#    TemperatureConverter.celsius_to_fahrenheit(100) needs no object.
#
# 5. In a real project, 90% of your methods will be instance methods.
#    Class methods and static methods are less common but very useful.


# --- KEY TAKEAWAYS ---
#
# 1. Instance methods: def method(self, ...) -- most common.
#    Use when you need to access or modify the object's data.
#
# 2. Class methods: @classmethod + def method(cls, ...).
#    Use for alternative constructors or working with class data.
#
# 3. Static methods: @staticmethod + def method(...).
#    Use for utility/helper functions that logically belong to the class.
#
# 4. Methods can return values, modify the object, or both.
#    Methods can call other methods on the same object with self.method().
#
# 5. The first argument (self/cls) is passed by Python automatically.
#    You define it, but you never pass it when calling the method.


# --- TRY IT YOURSELF ---
#
# 1. Create a class "Playlist" with:
#    - Instance: name, songs (list)
#    - Instance methods: add_song(), remove_song(), show_playlist()
#    - Class method: from_list(name, song_list) -- alternative constructor
#    - Static method: is_valid_name(name) -- returns True if name isn't empty
#
# 2. Create a "Circle" class with:
#    - Instance attribute: radius
#    - Instance methods: area(), circumference()
#    - Class method: from_diameter(d) -- creates a circle from diameter
#    - Static method: unit_circle() -- always returns a circle with radius=1
#    Hint: import math and use math.pi
#
# 3. Think about the ShoppingCart class. What would happen if show_receipt()
#    calculated the total itself instead of calling get_total()?
#    Why is calling get_total() better? (Hint: DRY principle)
#
# 4. For the Employee class, why is set_raise_rate a class method
#    instead of an instance method? What would go wrong if it
#    used "self" instead of "cls"?
