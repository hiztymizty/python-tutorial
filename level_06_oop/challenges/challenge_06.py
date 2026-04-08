# ============================================
# Level 6 - Challenge 6: Animal Inheritance
# ============================================
# Task:
# Create an inheritance hierarchy:
#   - Animal (parent) with:
#     * Attributes: name, age, species
#     * Methods: eat(), sleep(), describe()
#   - Dog(Animal) with:
#     * Extra attribute: breed
#     * Extra methods: bark(), fetch(item)
#   - Cat(Animal) with:
#     * Extra attribute: indoor (True/False)
#     * Extra methods: purr(), scratch(item)
#   - Bird(Animal) with:
#     * Extra attribute: can_fly
#     * Extra methods: sing(), fly() (check can_fly first!)
#
# Create instances of each. Show inherited methods working.
# Use isinstance() to check types.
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
    def __init__(self, name, age, species):
        self.name = name
        self.age = age
        self.species = species

    def eat(self, food):
        return f"{self.name} the {self.species} is eating {food}. Nom nom!"

    def sleep(self):
        return f"{self.name} the {self.species} is sleeping. Zzz..."

    def describe(self):
        return f"{self.name} is a {self.age}-year-old {self.species}."


class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age, "Dog")
        self.breed = breed
        self.tricks = []

    def bark(self):
        return f"{self.name} the {self.breed} barks: Woof! Woof!"

    def fetch(self, item):
        return f"{self.name} fetches the {item} and brings it back!"

    def learn_trick(self, trick):
        self.tricks.append(trick)
        return f"{self.name} learned '{trick}'!"

    def show_tricks(self):
        if not self.tricks:
            return f"{self.name} doesn't know any tricks yet."
        return f"{self.name}'s tricks: {', '.join(self.tricks)}"


class Cat(Animal):
    def __init__(self, name, age, indoor=True):
        super().__init__(name, age, "Cat")
        self.indoor = indoor
        self.mood = "content"

    def purr(self):
        self.mood = "happy"
        return f"{self.name} purrs: Purrr... (mood: {self.mood})"

    def scratch(self, item):
        return f"{self.name} scratches the {item}! Bad kitty!"

    def describe(self):
        # Override to add indoor/outdoor info
        base = super().describe()
        location = "indoor" if self.indoor else "outdoor"
        return f"{base} ({location} cat, mood: {self.mood})"


class Bird(Animal):
    def __init__(self, name, age, species="Bird", can_fly=True):
        super().__init__(name, age, species)
        self.can_fly = can_fly

    def sing(self):
        return f"{self.name} the {self.species} sings: Tweet tweet!"

    def fly(self):
        if self.can_fly:
            return f"{self.name} spreads wings and flies high!"
        return f"{self.name} flaps wings but can't fly. (It's okay, still awesome!)"


# --- Test everything ---
print("=== Creating Animals ===")
buddy = Dog("Buddy", 3, "Golden Retriever")
whiskers = Cat("Whiskers", 5, indoor=True)
tweety = Bird("Tweety", 2, "Canary")
kiwi = Bird("Kiwi", 4, "Penguin", can_fly=False)

# Inherited methods work on all
print("\n=== Inherited Methods ===")
for animal in [buddy, whiskers, tweety, kiwi]:
    print(f"  {animal.describe()}")
    print(f"  {animal.eat('food')}")
    print(f"  {animal.sleep()}")
    print()

# Child-specific methods
print("=== Dog-Specific ===")
print(f"  {buddy.bark()}")
print(f"  {buddy.fetch('ball')}")
print(f"  {buddy.learn_trick('shake')}")
print(f"  {buddy.learn_trick('roll over')}")
print(f"  {buddy.show_tricks()}")

print("\n=== Cat-Specific ===")
print(f"  {whiskers.purr()}")
print(f"  {whiskers.scratch('couch')}")
print(f"  {whiskers.describe()}")  # Overridden!

print("\n=== Bird-Specific ===")
print(f"  {tweety.sing()}")
print(f"  {tweety.fly()}")       # Can fly
print(f"  {kiwi.fly()}")         # Can't fly

# isinstance checks
print("\n=== isinstance() Checks ===")
print(f"  Is buddy a Dog? {isinstance(buddy, Dog)}")
print(f"  Is buddy an Animal? {isinstance(buddy, Animal)}")
print(f"  Is buddy a Cat? {isinstance(buddy, Cat)}")
print(f"  Is whiskers an Animal? {isinstance(whiskers, Animal)}")
print(f"  Is kiwi a Bird? {isinstance(kiwi, Bird)}")

# Mixed list with type checking
print("\n=== Animal Sounds ===")
zoo = [buddy, whiskers, tweety, kiwi]
for animal in zoo:
    if isinstance(animal, Dog):
        print(f"  {animal.bark()}")
    elif isinstance(animal, Cat):
        print(f"  {animal.purr()}")
    elif isinstance(animal, Bird):
        print(f"  {animal.sing()}")
