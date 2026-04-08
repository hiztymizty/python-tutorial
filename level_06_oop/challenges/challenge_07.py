# ============================================
# Level 6 - Challenge 7: Override the speak() Method
# ============================================
# Task:
# Create an Animal base class with a speak() method that
# returns "..." (generic animal sound).
#
# Create at least 5 child classes that override speak():
#   - Dog -> "Woof! Woof!"
#   - Cat -> "Meow!"
#   - Cow -> "Moo!"
#   - (2 more of your choice)
#
# Then create a function called animal_sounds(animals) that:
#   - Takes a list of animal objects
#   - Calls speak() on each one
#   - Demonstrates polymorphism!
#
# BONUS: Create a LoudAnimal child that uses super() to
# EXTEND speak() by adding "!!!" to whatever the parent says.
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

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} says: ..."

    def __str__(self):
        return f"{self.__class__.__name__} named {self.name}"


class Dog(Animal):
    def speak(self):
        return f"{self.name} says: Woof! Woof!"


class Cat(Animal):
    def speak(self):
        return f"{self.name} says: Meow!"


class Cow(Animal):
    def speak(self):
        return f"{self.name} says: Moo!"


class Snake(Animal):
    def speak(self):
        return f"{self.name} says: Hisss!"


class Frog(Animal):
    def speak(self):
        return f"{self.name} says: Ribbit!"


class Parrot(Animal):
    def __init__(self, name, phrase="Polly wants a cracker"):
        super().__init__(name)
        self.phrase = phrase

    def speak(self):
        return f'{self.name} says: "{self.phrase}!"'


# BONUS: LoudAnimal extends speak() with super()
class LoudDog(Dog):
    def speak(self):
        # Get the parent's (Dog's) speak result, then make it LOUD
        normal = super().speak()
        return normal.upper() + " !!!"


class LoudCat(Cat):
    def speak(self):
        normal = super().speak()
        return normal.upper() + " !!!"


# Polymorphic function
def animal_sounds(animals):
    """Call speak() on every animal -- polymorphism in action!"""
    print("  --- Animal Sound Check ---")
    for animal in animals:
        print(f"  {animal.speak()}")
    print("  --- Done ---")
    print()


# --- Test it! ---
print("=== All Animals ===")
zoo = [
    Dog("Buddy"),
    Cat("Whiskers"),
    Cow("Bessie"),
    Snake("Slinky"),
    Frog("Freddy"),
    Parrot("Polly", "Hello there"),
]
animal_sounds(zoo)

print("=== Loud Animals (super() extension) ===")
loud_ones = [
    LoudDog("MAX"),
    LoudCat("LUNA"),
]
animal_sounds(loud_ones)

print("=== Mixed Group ===")
mixed = [Dog("Rex"), LoudDog("BRUTUS"), Cat("Milo"), LoudCat("CLEO"), Frog("Kermit")]
animal_sounds(mixed)

# Show that they're all still Animals
print("=== Type Checks ===")
loud_dog = LoudDog("Thunder")
print(f"  Is LoudDog a Dog? {isinstance(loud_dog, Dog)}")
print(f"  Is LoudDog an Animal? {isinstance(loud_dog, Animal)}")
print(f"  LoudDog MRO: {[c.__name__ for c in LoudDog.__mro__]}")
