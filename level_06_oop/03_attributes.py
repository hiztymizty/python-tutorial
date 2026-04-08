# ============================================
# Level 6 - Lesson 3: Attributes
# ============================================
# Real-life analogy: Think about phone numbers.
# Your PERSONAL phone number is unique to you -- that's like an
# INSTANCE attribute. But the COUNTRY CODE (+1 for the US) is
# shared by everyone in the country -- that's a CLASS attribute.
#
# Instance attributes: each object gets its own copy (your name).
# Class attributes: shared by ALL objects of that class (species).
#
# What you'll learn:
# - Instance attributes (unique per object)
# - Class attributes (shared by all objects)
# - The difference between the two
# - Modifying attributes
# - Default attribute values
# ============================================


# --- THE CODE ---

# ---- Instance attributes (unique per object) ----
print("=== INSTANCE ATTRIBUTES ===")
print()

class Dog:
    def __init__(self, name, breed, age):
        # These are INSTANCE attributes.
        # Each Dog object gets its OWN copy.
        self.name = name
        self.breed = breed
        self.age = age
        self.tricks = []  # Each dog starts with an empty tricks list

    def learn_trick(self, trick):
        self.tricks.append(trick)
        print(f"{self.name} learned '{trick}'!")

    def show_tricks(self):
        if self.tricks:
            tricks_str = ", ".join(self.tricks)
            print(f"{self.name} knows: {tricks_str}")
        else:
            print(f"{self.name} doesn't know any tricks yet.")


buddy = Dog("Buddy", "Labrador", 3)
luna = Dog("Luna", "Husky", 2)

# Each dog has its OWN name, breed, age, and tricks list
buddy.learn_trick("sit")
buddy.learn_trick("shake")
luna.learn_trick("roll over")

buddy.show_tricks()   # Buddy knows: sit, shake
luna.show_tricks()    # Luna knows: roll over
# They don't share tricks -- each has its own list!


# ---- Class attributes (shared by all objects) ----
print()
print("=== CLASS ATTRIBUTES ===")
print()

class Dog2:
    # CLASS attributes -- defined OUTSIDE __init__, directly in the class.
    # These are shared by ALL Dog2 objects.
    species = "Canis familiaris"   # All dogs are the same species
    legs = 4                       # All dogs have 4 legs
    dog_count = 0                  # Track how many dogs exist

    def __init__(self, name, breed):
        # INSTANCE attributes -- unique per object
        self.name = name
        self.breed = breed
        # Increment the class-level counter
        Dog2.dog_count += 1

    def describe(self):
        return f"{self.name} ({self.breed}) -- Species: {self.species}, Legs: {self.legs}"


rex = Dog2("Rex", "German Shepherd")
bella = Dog2("Bella", "Poodle")
charlie = Dog2("Charlie", "Bulldog")

print(rex.describe())
print(bella.describe())
print(charlie.describe())
print()

# Class attributes are the same for everyone
print(f"Rex's species: {rex.species}")
print(f"Bella's species: {bella.species}")
print(f"Are they the same? {rex.species is bella.species}")  # True!
print()

# dog_count is shared -- it tracks ALL dogs
print(f"Total dogs created: {Dog2.dog_count}")  # 3


# ---- Class vs instance: the key difference ----
print()
print("=== CLASS vs INSTANCE ATTRIBUTES ===")
print()

class Employee:
    # Class attribute
    company = "TechCorp"
    employee_count = 0

    def __init__(self, name, role, salary):
        # Instance attributes
        self.name = name
        self.role = role
        self.salary = salary
        Employee.employee_count += 1

    def describe(self):
        return f"{self.name} -- {self.role} at {self.company} (${self.salary:,}/yr)"


alice = Employee("Alice", "Engineer", 95000)
bob = Employee("Bob", "Designer", 85000)

print(alice.describe())
print(bob.describe())
print(f"Total employees: {Employee.employee_count}")
print()

# Accessing class attribute through the class itself
print(f"Company (via class): {Employee.company}")
# Accessing class attribute through an instance
print(f"Company (via alice): {alice.company}")
print(f"Company (via bob): {bob.company}")


# ---- What happens when you modify class attributes? ----
print()
print("=== MODIFYING CLASS ATTRIBUTES ===")
print()

# Changing it through the CLASS affects ALL objects
print(f"Before: Alice's company = {alice.company}")
print(f"Before: Bob's company = {bob.company}")

Employee.company = "MegaCorp"  # Change it through the CLASS

print(f"After: Alice's company = {alice.company}")
print(f"After: Bob's company = {bob.company}")
print("Both changed! Because they share the same class attribute.")

print()

# BUT: if you set it on an INSTANCE, it creates a NEW instance attribute
# that SHADOWS (hides) the class attribute for that one object.
alice.company = "StartupInc"  # This creates an INSTANCE attribute on alice only!

print(f"Alice's company: {alice.company}")   # StartupInc (instance attribute)
print(f"Bob's company: {bob.company}")       # MegaCorp (still class attribute)
print(f"Class company: {Employee.company}")  # MegaCorp (unchanged)
print("Alice got her own copy. Bob still shares the class version.")


# ---- Default attribute values ----
print()
print("=== DEFAULT ATTRIBUTE VALUES ===")
print()

class Player:
    def __init__(self, name, character_class, level=1, health=100, gold=50):
        self.name = name
        self.character_class = character_class
        self.level = level        # Default: 1
        self.health = health      # Default: 100
        self.gold = gold          # Default: 50
        self.inventory = []       # Always starts empty

    def status(self):
        return (f"{self.name} (Lvl {self.level} {self.character_class}) "
                f"-- HP: {self.health}, Gold: {self.gold}")


# Using all defaults
hero1 = Player("Aria", "Mage")
print(hero1.status())   # Level 1, 100 HP, 50 gold

# Overriding some defaults
hero2 = Player("Thorin", "Warrior", level=5, health=200, gold=500)
print(hero2.status())   # Level 5, 200 HP, 500 gold

# Overriding just one default
hero3 = Player("Shadow", "Rogue", gold=200)
print(hero3.status())   # Level 1, 100 HP, 200 gold


# ---- Modifying instance attributes ----
print()
print("=== MODIFYING INSTANCE ATTRIBUTES ===")
print()

class Thermostat:
    def __init__(self, location, temperature=68):
        self.location = location
        self.temperature = temperature

    def heat_up(self, degrees=1):
        self.temperature += degrees
        print(f"{self.location}: Temperature raised to {self.temperature}F")

    def cool_down(self, degrees=1):
        self.temperature -= degrees
        print(f"{self.location}: Temperature lowered to {self.temperature}F")

    def set_temperature(self, temp):
        self.temperature = temp
        print(f"{self.location}: Temperature set to {self.temperature}F")

    def status(self):
        print(f"{self.location}: Currently {self.temperature}F")


living_room = Thermostat("Living Room", 70)
bedroom = Thermostat("Bedroom", 65)

living_room.status()
bedroom.status()

print()
living_room.heat_up(3)
bedroom.cool_down(2)
living_room.status()
bedroom.status()


# ---- Summary: How to tell them apart ----
print()
print("=== QUICK REFERENCE ===")
print()
print("INSTANCE attributes:")
print("  - Defined inside __init__ with self.attribute = value")
print("  - Each object gets its OWN copy")
print("  - Changing one object's attribute does NOT affect others")
print("  - Example: self.name = 'Buddy' (each dog has its own name)")
print()
print("CLASS attributes:")
print("  - Defined OUTSIDE __init__, directly under the class")
print("  - Shared by ALL objects of that class")
print("  - Changing via ClassName.attribute affects ALL objects")
print("  - Example: species = 'Canis familiaris' (all dogs share this)")


# --- WHAT JUST HAPPENED? ---
#
# 1. INSTANCE attributes are defined in __init__ with self.xxx = value.
#    Each object gets its own copy. buddy.name and luna.name are different.
#
# 2. CLASS attributes are defined directly in the class body (outside __init__).
#    All objects share them. Dog2.species is the same for every dog.
#
# 3. Class attributes are great for things ALL objects share:
#    - Constants (species, number of legs)
#    - Counters (how many objects were created)
#
# 4. If you assign to an instance (alice.company = "X"), it creates a
#    NEW instance attribute that hides the class attribute for that object.
#    Other objects still see the class attribute.
#
# 5. Default values in __init__ (level=1) let you create objects
#    without specifying every single detail.
#
# 6. Methods can modify instance attributes (heat_up changes temperature).
#    This is how objects change their own state.


# --- KEY TAKEAWAYS ---
#
# 1. Instance attribute = defined in __init__ with self.x = value.
#    Unique to each object. Like your personal phone number.
#
# 2. Class attribute = defined in the class body, outside __init__.
#    Shared by all objects. Like the country code.
#
# 3. Access either with dot notation: object.attribute or Class.attribute.
#
# 4. Modify class attributes through the CLASS (Dog2.species = "X"),
#    not through an instance, or you'll accidentally create an
#    instance attribute that shadows the class attribute.
#
# 5. Use default parameter values in __init__ for optional attributes.
#
# 6. Instance attributes can be modified through methods. This is
#    the normal, clean way to change an object's data.


# --- TRY IT YOURSELF ---
#
# 1. Create a class called "Car" with:
#    - Class attribute: wheels = 4 (all cars have 4 wheels)
#    - Instance attributes: make, model, year, mileage (default 0)
#    - A method drive(miles) that adds to mileage
#    Create 2 cars, drive them different amounts, print their mileage.
#
# 2. Create a class "Student" with:
#    - Class attribute: school = "Python Academy"
#    - Instance attributes: name, grade, gpa
#    Create 3 students. Print their school. Change the school
#    through the class. Do all students see the change?
#
# 3. Create a class "Scoreboard" that tracks:
#    - Class attribute: total_games_played (starts at 0)
#    - Instance attributes: team_name, wins, losses
#    - A method play_game(won=True) that updates wins or losses
#      and increments total_games_played
#    Create 2 teams, play some games, print stats.
#
# 4. What's the difference between Dog2.species and rex.species?
#    When would they give different results?
