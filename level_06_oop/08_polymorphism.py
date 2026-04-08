# ============================================
# Level 6 - Lesson 8: Polymorphism
# ============================================
# Real-life analogy: The word "speak."
# Tell a dog to speak --> it barks.
# Tell a cat to speak --> it meows.
# Tell a human to speak --> they talk.
# SAME command, DIFFERENT result depending on WHO you ask.
#
# Another analogy: a power outlet.
# You can plug in a lamp, a phone charger, or a blender.
# The outlet doesn't care WHAT you plug in -- it just provides
# power. Each device uses that power differently.
# The outlet is "polymorphic" -- it works with many types.
#
# What you'll learn:
# - Polymorphism: same interface, different behavior
# - Polymorphism through inheritance (method overriding)
# - Polymorphism through duck typing
# - Polymorphism with functions that accept different types
# ============================================


# --- THE CODE ---

# ---- Polymorphism with inheritance ----
print("=== POLYMORPHISM WITH INHERITANCE ===")
print()

# The "speak" analogy in code:

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."


class Dog(Animal):
    def speak(self):
        return f"{self.name} says: Woof! Woof!"


class Cat(Animal):
    def speak(self):
        return f"{self.name} says: Meow!"


class Cow(Animal):
    def speak(self):
        return f"{self.name} says: Moo!"


class Duck(Animal):
    def speak(self):
        return f"{self.name} says: Quack!"


# Here's the magic: ONE loop, MANY types, DIFFERENT behavior
animals = [Dog("Buddy"), Cat("Whiskers"), Cow("Bessie"), Duck("Donald")]

for animal in animals:
    print(f"  {animal.speak()}")

# We called .speak() on every object.
# Python figured out WHICH speak() to run based on the object's type.
# That's polymorphism -- "many forms."

print()
print("Same method call --> Different results!")
print("That is polymorphism in action.")


# ---- Polymorphism with functions ----
print()
print()
print("=== POLYMORPHISM WITH FUNCTIONS ===")
print()

# You can write a function that works with ANY type that has
# the right methods. It doesn't care about the specific class.

def animal_concert(animals):
    """Make all animals speak -- works with ANY animal type!"""
    print("  --- Animal Concert ---")
    for animal in animals:
        # This function doesn't check the type.
        # It just calls .speak() and trusts the object to handle it.
        print(f"  {animal.speak()}")
    print("  --- End of Concert ---")


# Works with any mix of animals!
animal_concert([Dog("Rex"), Cat("Luna"), Duck("Daffy"), Cow("Moosey")])

# We can add a NEW animal class and it works WITHOUT changing the function:
print()

class Parrot(Animal):
    def __init__(self, name, phrase):
        super().__init__(name)
        self.phrase = phrase

    def speak(self):
        return f'{self.name} says: "{self.phrase}!"'


# Parrot works with animal_concert even though the function
# was written BEFORE Parrot existed!
animal_concert([Parrot("Polly", "Polly wants a cracker"),
                Dog("Bruno"),
                Parrot("Iago", "I'm surrounded by idiots")])


# ---- Polymorphism with shapes (practical example) ----
print()
print()
print("=== PRACTICAL: SHAPE CALCULATOR ===")
print()

import math

class Shape:
    def area(self):
        return 0

    def perimeter(self):
        return 0


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def __str__(self):
        return f"Rectangle({self.width}x{self.height})"


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius

    def __str__(self):
        return f"Circle(r={self.radius})"


class Triangle(Shape):
    def __init__(self, a, b, c, height=None):
        self.a = a
        self.b = b
        self.c = c
        # For area, we'll use base (a) and height
        self._height = height if height else 0

    def area(self):
        if self._height:
            return 0.5 * self.a * self._height
        # Heron's formula if no height given
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self):
        return self.a + self.b + self.c

    def __str__(self):
        return f"Triangle({self.a}, {self.b}, {self.c})"


# This function works with ANY shape -- it just calls area() and perimeter()
def print_shape_info(shape):
    """Works with any object that has area() and perimeter() methods."""
    print(f"  {shape}")
    print(f"    Area: {shape.area():.2f}")
    print(f"    Perimeter: {shape.perimeter():.2f}")
    print()


shapes = [
    Rectangle(5, 3),
    Circle(4),
    Triangle(3, 4, 5, height=4),
    Rectangle(10, 10),
    Circle(1),
]

for shape in shapes:
    print_shape_info(shape)

# Total area of ALL shapes (polymorphism makes this elegant)
total_area = sum(shape.area() for shape in shapes)
print(f"Total area of all shapes: {total_area:.2f}")


# ---- Duck typing: "If it walks like a duck..." ----
print()
print()
print("=== DUCK TYPING ===")
print()

# "If it walks like a duck and quacks like a duck, it's a duck."
#
# Python doesn't care about the CLASS of an object.
# It only cares about whether the object has the right METHODS.
#
# This means classes DON'T need to inherit from the same parent
# to be used polymorphically!

class Dog2:
    """A standalone Dog class -- NOT inheriting from Animal."""
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} barks: Woof!"


class Cat2:
    """A standalone Cat class -- NOT inheriting from Animal."""
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} meows: Meow!"


class Robot:
    """A Robot -- definitely NOT an animal, but it can speak!"""
    def __init__(self, model):
        self.name = model  # Has a 'name' attribute just like animals

    def speak(self):
        return f"Robot {self.name} says: BEEP BOOP!"


class RubberDuck:
    """A toy -- has speak() so it 'quacks like a duck'."""
    def __init__(self):
        self.name = "Rubber Duck"

    def speak(self):
        return f"{self.name} squeaks: Squeak!"


# NONE of these share a parent class!
# But they ALL have a speak() method.
# Python doesn't care about lineage -- it cares about capability.

speakers = [Dog2("Rex"), Cat2("Luna"), Robot("TX-42"), RubberDuck()]

print("Duck typing in action:")
for speaker in speakers:
    print(f"  {speaker.speak()}")

print()
print("Python doesn't ask 'What ARE you?'")
print("Python asks 'What can you DO?'")
print("If it has .speak(), we can call .speak() -- that's duck typing.")


# ---- Polymorphism with built-in functions ----
print()
print()
print("=== POLYMORPHISM WITH BUILT-INS ===")
print()

# Python's built-in functions are polymorphic!
# len(), str(), +, == all work differently depending on the type.

# len() works with strings, lists, dicts, sets...
print(f"len('hello')     = {len('hello')}")       # 5 characters
print(f"len([1, 2, 3])   = {len([1, 2, 3])}")     # 3 items
print(f"len({{'a': 1}})    = {len({'a': 1})}")     # 1 key-value pair

print()

# + works differently for different types
print(f"5 + 3            = {5 + 3}")               # Addition
print(f"'hello' + ' world' = {'hello' + ' world'}")  # Concatenation
print(f"[1, 2] + [3, 4]  = {[1, 2] + [3, 4]}")      # List joining

print()

# str() adapts to whatever you give it
print(f"str(42)          = '{str(42)}'")
print(f"str(3.14)        = '{str(3.14)}'")
print(f"str([1, 2])      = '{str([1, 2])}'")
print(f"str(True)        = '{str(True)}'")

print()
print("Built-in functions are polymorphic:")
print("  len() asks each object 'how long are you?'")
print("  str() asks each object 'describe yourself as text'")
print("  +    asks each object 'what does adding mean for you?'")
print("(We'll learn to make our own objects work with these in Lesson 9!)")


# ---- Practical: payment processing system ----
print()
print()
print("=== PRACTICAL: PAYMENT SYSTEM ===")
print()

class Payment:
    """Base payment class."""
    def __init__(self, amount):
        self.amount = amount
        self.processed = False

    def process(self):
        self.processed = True
        return f"Processed ${self.amount:.2f}"

    def receipt(self):
        status = "PAID" if self.processed else "PENDING"
        return f"[{status}] ${self.amount:.2f} via {self.__class__.__name__}"


class CreditCardPayment(Payment):
    def __init__(self, amount, card_number):
        super().__init__(amount)
        self.card_last_four = card_number[-4:]

    def process(self):
        self.processed = True
        return f"Charged ${self.amount:.2f} to card ending in {self.card_last_four}"


class PayPalPayment(Payment):
    def __init__(self, amount, email):
        super().__init__(amount)
        self.email = email

    def process(self):
        self.processed = True
        return f"Sent ${self.amount:.2f} request to {self.email}"


class CashPayment(Payment):
    def process(self):
        self.processed = True
        return f"Received ${self.amount:.2f} in cash"


# A checkout function that works with ANY payment type
def checkout(items, payment):
    """Process a purchase -- works with any payment method!"""
    total = sum(items.values())
    print(f"  Items: {', '.join(items.keys())}")
    print(f"  Total: ${total:.2f}")
    print(f"  {payment.process()}")
    print(f"  {payment.receipt()}")
    print()


# Same function, different payment types
order = {"Laptop": 999.99, "Mouse": 29.99, "Keyboard": 79.99}

print("Customer 1 (Credit Card):")
checkout(order, CreditCardPayment(1109.97, "4532015112830366"))

print("Customer 2 (PayPal):")
checkout(order, PayPalPayment(1109.97, "jane@email.com"))

print("Customer 3 (Cash):")
checkout(order, CashPayment(1109.97))


# --- WHAT JUST HAPPENED? ---
#
# 1. POLYMORPHISM means "many forms." Same method name, different
#    behavior depending on which object you call it on.
#    animal.speak() --> Woof, Meow, Moo, or Quack.
#
# 2. With INHERITANCE polymorphism, child classes override parent
#    methods. The function doesn't need to know the specific type.
#    animal_concert() works with ANY animal.
#
# 3. With DUCK TYPING, classes don't even need a shared parent.
#    If an object has the right methods, Python uses them.
#    Robot and RubberDuck work with speak() even without Animal.
#
# 4. Functions become more FLEXIBLE with polymorphism.
#    checkout() works with CreditCard, PayPal, or Cash.
#    You can add a new payment type WITHOUT changing checkout().
#
# 5. Python's own built-in functions (len, str, +) are polymorphic.
#    They work differently based on what type they receive.


# --- KEY TAKEAWAYS ---
#
# 1. Polymorphism = "same interface, different behavior."
#    Call .speak() on any animal and each responds its own way.
#
# 2. Inheritance polymorphism: children override parent methods.
#    Write a function that accepts the parent type, and it works
#    with all children automatically.
#
# 3. Duck typing: "if it has the right methods, it works."
#    Python doesn't check types, it checks capabilities.
#    No shared parent needed!
#
# 4. Polymorphism makes your code:
#    - More FLEXIBLE (works with many types)
#    - More EXTENSIBLE (add new types without changing old code)
#    - More READABLE (one function that works for all cases)
#
# 5. Built-in Python is full of polymorphism:
#    len() works on str, list, dict, tuple, set...
#    + works on numbers, strings, lists...
#    for works on anything iterable...
#
# 6. A good design principle: "Program to an interface, not an
#    implementation." Write code that relies on METHOD NAMES,
#    not specific CLASSES.


# --- TRY IT YOURSELF ---
#
# 1. Create a Musician base class with play() method.
#    Create Guitarist, Drummer, and Pianist that override play().
#    Write a band_practice(musicians) function that calls play()
#    on each musician.
#
# 2. Create three unrelated classes (no shared parent):
#    Printer, Speaker, Screen -- each with display(message).
#    Write a broadcast(devices, message) function that calls
#    display(message) on each device. (Duck typing!)
#
# 3. Create an Exporter class with export(data) method.
#    Create CSVExporter, JSONExporter, and HTMLExporter children.
#    Each should format the same data differently.
#    Write a save_report(data, exporter) function.
#
# 4. Think of 3 real-world examples of polymorphism:
#    Where the same "action" produces different results depending
#    on who/what performs it. (Like "drive" for car vs bicycle.)
