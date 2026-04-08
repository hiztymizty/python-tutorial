# ============================================
# Level 6 - Lesson 1: What Is Object-Oriented Programming?
# ============================================
# Real-life analogy: Think about a cookie cutter and cookies.
# The cookie cutter is the TEMPLATE (class). Each cookie you
# stamp out is a separate THING (object). They all have the
# same shape, but each can be decorated differently.
#
# Another analogy: A Dog is a real-world "object."
# Every dog has DATA: name, breed, age, color.
# Every dog has BEHAVIOR: bark, sit, fetch, wag tail.
# OOP lets you model this in code.
#
# What you'll learn:
# - What procedural programming is (what you've done so far)
# - What object-oriented programming is
# - Why OOP exists and when it helps
# - How real-world things map to code objects
# - Preview of what we'll build in this level
# ============================================


# --- THE CODE ---

# ---- Procedural style (what you've been doing) ----
# In procedural programming, you write step-by-step instructions.
# Data and functions are separate.

print("=== PROCEDURAL STYLE ===")
print()

# Data is just floating around in variables
dog1_name = "Buddy"
dog1_breed = "Golden Retriever"
dog1_age = 3

dog2_name = "Luna"
dog2_breed = "German Shepherd"
dog2_age = 5

# Functions are separate from the data
def describe_dog(name, breed, age):
    return f"{name} is a {age}-year-old {breed}."

def dog_bark(name):
    return f"{name} says: Woof! Woof!"

print(describe_dog(dog1_name, dog1_breed, dog1_age))
print(dog_bark(dog1_name))
print(describe_dog(dog2_name, dog2_breed, dog2_age))
print(dog_bark(dog2_name))

# This works, but imagine having 50 dogs...
# You'd need dog1_name, dog2_name, dog3_name, dog4_name...
# It gets messy FAST.


# ---- Object-oriented style (what we're learning NOW) ----
# In OOP, you bundle DATA and BEHAVIOR together into one unit.

print()
print("=== OBJECT-ORIENTED STYLE ===")
print()

class Dog:
    """A simple Dog class -- our first blueprint!"""

    def __init__(self, name, breed, age):
        self.name = name      # Data (attribute)
        self.breed = breed    # Data (attribute)
        self.age = age        # Data (attribute)

    def describe(self):       # Behavior (method)
        return f"{self.name} is a {self.age}-year-old {self.breed}."

    def bark(self):           # Behavior (method)
        return f"{self.name} says: Woof! Woof!"


# Create dog objects from the blueprint
buddy = Dog("Buddy", "Golden Retriever", 3)
luna = Dog("Luna", "German Shepherd", 5)

print(buddy.describe())
print(buddy.bark())
print(luna.describe())
print(luna.bark())

# Want 50 dogs? No problem. Each one is a clean, self-contained object.
# No messy variable names. No passing data to every function.


# ---- Real-world objects everywhere ----
# Think about objects in your daily life:
#
#  OBJECT         DATA (attributes)            BEHAVIOR (methods)
#  ------         -----------------            ------------------
#  Phone          brand, model, battery_level  call(), text(), charge()
#  Bank Account   owner, balance, account_num  deposit(), withdraw()
#  Car            make, model, speed, fuel     drive(), brake(), refuel()
#  Student        name, grade, gpa             study(), take_exam()
#  Song           title, artist, duration      play(), pause(), skip()

print()
print("=== REAL-WORLD MAPPING ===")
print()

class Phone:
    """Another example: a Phone as an object."""

    def __init__(self, brand, model, battery_level=100):
        self.brand = brand
        self.model = model
        self.battery_level = battery_level

    def make_call(self, contact):
        if self.battery_level > 5:
            self.battery_level -= 5
            return f"Calling {contact}... (Battery: {self.battery_level}%)"
        else:
            return "Battery too low to make a call!"

    def check_battery(self):
        return f"{self.brand} {self.model}: Battery at {self.battery_level}%"


my_phone = Phone("Apple", "iPhone 15")
print(my_phone.check_battery())
print(my_phone.make_call("Mom"))
print(my_phone.make_call("Best Friend"))
print(my_phone.check_battery())


# ---- Why OOP? The big picture ----
print()
print("=== WHY OOP MATTERS ===")
print()

# OOP gives you four super powers:
# 1. ENCAPSULATION  -- Bundle data + behavior together. Hide messy details.
# 2. INHERITANCE    -- Create new classes based on existing ones.
# 3. POLYMORPHISM   -- Same action, different behavior for different objects.
# 4. COMPOSITION    -- Build complex things from simpler things.
#
# Don't worry about memorizing these now. We'll spend an entire lesson
# on each one. By the end of this level, they'll feel natural.

superpowers = ["Encapsulation", "Inheritance", "Polymorphism", "Composition"]
print("The 4 pillars of OOP:")
for i, power in enumerate(superpowers, 1):
    print(f"  {i}. {power}")

print()
print("We will master ALL of these in the lessons ahead!")


# --- WHAT JUST HAPPENED? ---
#
# 1. We saw PROCEDURAL style -- data and functions are separate.
#    dog1_name = "Buddy" lives on its own.
#    describe_dog(name, breed, age) is a standalone function.
#    This gets messy as programs grow.
#
# 2. We saw OBJECT-ORIENTED style -- data and functions are bundled.
#    class Dog: defines a BLUEPRINT.
#    buddy = Dog("Buddy", "Golden Retriever", 3) creates an OBJECT.
#    buddy.describe() calls a METHOD on that specific object.
#    Everything about Buddy lives inside the buddy object.
#
# 3. We mapped real-world things to code objects.
#    A phone has data (brand, battery) and behavior (make_call).
#    OOP lets you model the real world naturally.
#
# 4. We previewed the four pillars of OOP.
#    Encapsulation, Inheritance, Polymorphism, Composition.
#    These are the big ideas we will learn one by one.


# --- KEY TAKEAWAYS ---
#
# 1. Procedural programming = step-by-step instructions with separate
#    data and functions. Great for small scripts, messy for big programs.
#
# 2. OOP = organize code around OBJECTS that bundle data + behavior.
#    A class is the blueprint. An object is the thing built from it.
#
# 3. Real-world thinking: any "thing" can be an object.
#    It has attributes (what it IS) and methods (what it DOES).
#
# 4. OOP has four pillars: Encapsulation, Inheritance,
#    Polymorphism, and Composition. We will master each one.
#
# 5. You don't ALWAYS need OOP. Small scripts work fine with functions.
#    But as programs grow, OOP keeps everything organized and reusable.


# --- TRY IT YOURSELF ---
#
# 1. Think of 3 real-world objects. For each one, list:
#    - At least 3 attributes (data it has)
#    - At least 3 methods (things it can do)
#    Write your answers as comments below.
#
# 2. Look at the Dog class above. Can you add a new method called
#    birthday() that increases the dog's age by 1 and prints a message?
#    Try it: buddy.birthday() should make buddy.age go from 3 to 4.
#
# 3. Create a simple Car class with:
#    - Attributes: make, model, year
#    - A method: honk() that prints "BEEP BEEP!"
#    Create two car objects and call honk() on each.
#
# 4. Why would the procedural approach get messy with 100 dogs?
#    Think about how many variables you'd need to create.
