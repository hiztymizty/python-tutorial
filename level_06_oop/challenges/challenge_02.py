# ============================================
# Level 6 - Challenge 2: Create a Dog Class
# ============================================
# Task:
# Create a Dog class with:
#   - Attributes: name, breed, age, energy (starts at 100)
#   - Methods:
#     bark() -- prints a barking message
#     play() -- decreases energy by 20, prints playing message
#     rest() -- increases energy by 30 (max 100), prints resting
#     describe() -- prints all info about the dog
#
# Create at least 3 different Dog objects and demonstrate
# all methods. Show what happens when energy runs low.
# ============================================

# YOUR CODE HERE:

# class Dog:
#     ...


# Create at least 3 dogs:
# dog1 = Dog(...)
# dog2 = Dog(...)
# dog3 = Dog(...)

# Test all methods:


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

class Dog:
    def __init__(self, name, breed, age):
        self.name = name
        self.breed = breed
        self.age = age
        self.energy = 100

    def bark(self):
        if self.energy < 10:
            print(f"  {self.name} is too tired to bark... *whimper*")
        else:
            print(f"  {self.name} says: Woof! Woof! Woof!")
            self.energy -= 5

    def play(self):
        if self.energy < 20:
            print(f"  {self.name} is too tired to play. Let them rest!")
        else:
            self.energy -= 20
            print(f"  {self.name} is playing fetch! Energy: {self.energy}")

    def rest(self):
        self.energy = min(100, self.energy + 30)
        print(f"  {self.name} is resting... Zzz. Energy: {self.energy}")

    def describe(self):
        print(f"  Name: {self.name}")
        print(f"  Breed: {self.breed}")
        print(f"  Age: {self.age} years")
        print(f"  Energy: {self.energy}/100")


# Create 3 dogs
buddy = Dog("Buddy", "Golden Retriever", 3)
luna = Dog("Luna", "German Shepherd", 5)
max_dog = Dog("Max", "Poodle", 2)

# Describe all dogs
print("=== Meet the Dogs ===")
for dog in [buddy, luna, max_dog]:
    dog.describe()
    print()

# Play with Buddy until he's tired
print("=== Buddy Plays A Lot ===")
buddy.play()
buddy.play()
buddy.play()
buddy.play()     # Should have low energy
buddy.play()     # Too tired!
buddy.bark()     # Also too tired?

print()
print("=== Buddy Rests ===")
buddy.rest()
buddy.rest()
buddy.rest()     # Capped at 100
buddy.describe()

# Everyone barks!
print()
print("=== Bark Contest! ===")
for dog in [buddy, luna, max_dog]:
    dog.bark()
