# ============================================
# Level 6 - Lesson 6: Inheritance
# ============================================
# Real-life analogy: Think about animals.
# ALL animals can eat, sleep, and breathe. That's the "base."
# But a Dog can also bark, and a Cat can also purr.
# A Dog IS AN Animal. A Cat IS AN Animal.
#
# Instead of writing eat(), sleep(), breathe() for EVERY animal
# from scratch, you write it ONCE in an Animal class, and then
# Dog and Cat INHERIT all of those abilities automatically.
# Then each child just adds what makes it special.
#
# It's like inheriting traits from your parents. You get their
# eye color, height, etc. But you also develop your OWN unique
# traits on top of what you inherited.
#
# What you'll learn:
# - Parent (base) class and child (derived) class
# - class Dog(Animal): syntax
# - Child inherits all parent methods and attributes
# - super() to call parent's __init__
# - Adding new methods/attributes in child
# - isinstance() and issubclass()
# ============================================


# --- THE CODE ---

# ---- The problem: repetitive code without inheritance ----
print("=== THE PROBLEM: REPETITION ===")
print()

# Without inheritance, similar classes have tons of duplicated code:

class Dog_NoInherit:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        return f"{self.name} is eating."

    def sleep(self):
        return f"{self.name} is sleeping."

    def bark(self):
        return f"{self.name} says: Woof!"


class Cat_NoInherit:
    def __init__(self, name, age):
        self.name = name          # Same as Dog!
        self.age = age            # Same as Dog!

    def eat(self):                # SAME as Dog!
        return f"{self.name} is eating."

    def sleep(self):              # SAME as Dog!
        return f"{self.name} is sleeping."

    def purr(self):
        return f"{self.name} purrs: Purrr..."

# See the problem? eat() and sleep() are copy-pasted!
# What if we have 20 animal types? 20 copies of eat() and sleep()!
# If we want to change eat(), we'd have to change it 20 times.
# There's a better way...


# ---- Inheritance: write once, reuse everywhere ----
print("=== INHERITANCE: THE SOLUTION ===")
print()

# Step 1: Create a PARENT class with shared behavior
class Animal:
    """The parent/base class. Contains what ALL animals share."""

    def __init__(self, name, age, species):
        self.name = name
        self.age = age
        self.species = species

    def eat(self):
        return f"{self.name} the {self.species} is eating."

    def sleep(self):
        return f"{self.name} the {self.species} is sleeping."

    def describe(self):
        return f"{self.name} is a {self.age}-year-old {self.species}."


# Step 2: Create CHILD classes that inherit from Animal
class Dog(Animal):
    """Dog inherits from Animal. Dog IS AN Animal."""

    def __init__(self, name, age):
        # super() calls the PARENT's __init__
        # So Animal.__init__ sets name, age, and species for us
        super().__init__(name, age, "Dog")

    # Dog-specific method (not in Animal)
    def bark(self):
        return f"{self.name} says: Woof! Woof!"

    def fetch(self, item):
        return f"{self.name} fetches the {item}!"


class Cat(Animal):
    """Cat inherits from Animal. Cat IS AN Animal."""

    def __init__(self, name, age):
        super().__init__(name, age, "Cat")

    # Cat-specific method
    def purr(self):
        return f"{self.name} purrs: Purrr..."

    def knock_off_table(self, item):
        return f"{self.name} knocks the {item} off the table!"


# Create objects
buddy = Dog("Buddy", 3)
whiskers = Cat("Whiskers", 5)

# Inherited methods (from Animal) -- they just work!
print(buddy.describe())     # From Animal
print(buddy.eat())          # From Animal
print(buddy.sleep())        # From Animal
print(buddy.bark())         # Dog's own method
print(buddy.fetch("ball"))  # Dog's own method
print()
print(whiskers.describe())          # From Animal
print(whiskers.eat())               # From Animal
print(whiskers.purr())              # Cat's own method
print(whiskers.knock_off_table("vase"))  # Cat's own method

# The magic: Dog and Cat didn't define eat(), sleep(), or describe(),
# but they HAVE those methods because they inherited them from Animal!


# ---- Understanding super().__init__() ----
print()
print()
print("=== UNDERSTANDING super() ===")
print()

# super() gives you access to the PARENT class.
# super().__init__() calls the PARENT's __init__ method.
#
# Think of it like this:
# "Hey Parent, do your setup first, then I'll add my own stuff."

class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.is_running = False
        print(f"    Vehicle.__init__: Created {year} {make} {model}")

    def start(self):
        self.is_running = True
        return f"{self.make} {self.model} started!"

    def stop(self):
        self.is_running = False
        return f"{self.make} {self.model} stopped."


class Car(Vehicle):
    def __init__(self, make, model, year, num_doors=4):
        # First, let Vehicle set up make, model, year, is_running
        super().__init__(make, model, year)
        # Then, add Car-specific attributes
        self.num_doors = num_doors
        self.trunk_open = False
        print(f"    Car.__init__: Added {num_doors} doors and a trunk")

    def open_trunk(self):
        self.trunk_open = True
        return "Trunk is open!"

    def describe(self):
        return f"{self.year} {self.make} {self.model} ({self.num_doors}-door)"


class Motorcycle(Vehicle):
    def __init__(self, make, model, year, style="sport"):
        super().__init__(make, model, year)
        self.style = style
        print(f"    Motorcycle.__init__: Style = {style}")

    def wheelie(self):
        if self.is_running:
            return "Doing a wheelie!"
        return "Start the motorcycle first!"


print("Creating a Car:")
my_car = Car("Toyota", "Camry", 2024)
print(f"  {my_car.describe()}")
print(f"  {my_car.start()}")          # Inherited from Vehicle
print(f"  {my_car.open_trunk()}")     # Car's own method

print()
print("Creating a Motorcycle:")
my_bike = Motorcycle("Harley", "Sportster", 2023, "cruiser")
print(f"  {my_bike.start()}")         # Inherited from Vehicle
print(f"  {my_bike.wheelie()}")       # Motorcycle's own method


# ---- Adding new attributes in child classes ----
print()
print()
print("=== ADDING ATTRIBUTES IN CHILDREN ===")
print()

class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    def get_info(self):
        return f"[{self.employee_id}] {self.name} - ${self.salary:,}/year"

    def give_raise(self, amount):
        self.salary += amount
        return f"{self.name} got a ${amount:,} raise! New salary: ${self.salary:,}"


class Manager(Employee):
    def __init__(self, name, employee_id, salary, department):
        super().__init__(name, employee_id, salary)
        self.department = department      # New attribute
        self.team = []                    # New attribute

    def add_to_team(self, employee):
        self.team.append(employee)
        return f"Added {employee.name} to {self.department} team."

    def show_team(self):
        if not self.team:
            return f"{self.department} team is empty."
        team_names = ", ".join(emp.name for emp in self.team)
        return f"{self.department} team: {team_names}"


class Developer(Employee):
    def __init__(self, name, employee_id, salary, languages):
        super().__init__(name, employee_id, salary)
        self.languages = languages        # New attribute

    def code(self):
        langs = ", ".join(self.languages)
        return f"{self.name} is coding in {langs}!"


# Create employees
alice = Manager("Alice", "MGR001", 95000, "Engineering")
bob = Developer("Bob", "DEV001", 85000, ["Python", "JavaScript"])
carol = Developer("Carol", "DEV002", 82000, ["Python", "Rust"])

# Inherited methods work on all of them
print(alice.get_info())     # From Employee
print(bob.get_info())       # From Employee
print(carol.get_info())     # From Employee
print()

# Manager-specific methods
print(alice.add_to_team(bob))
print(alice.add_to_team(carol))
print(alice.show_team())
print()

# Developer-specific methods
print(bob.code())
print(carol.code())
print()

# Inherited methods still work
print(bob.give_raise(5000))


# ---- isinstance() and issubclass() ----
print()
print()
print("=== isinstance() and issubclass() ===")
print()

# isinstance(object, class) -- "Is this object an instance of this class?"
# issubclass(class, class) -- "Is this class a child of this class?"

buddy = Dog("Buddy", 3)
whiskers = Cat("Whiskers", 5)

# isinstance checks
print("isinstance checks:")
print(f"  Is buddy a Dog? {isinstance(buddy, Dog)}")           # True
print(f"  Is buddy an Animal? {isinstance(buddy, Animal)}")    # True! Dog IS an Animal
print(f"  Is buddy a Cat? {isinstance(buddy, Cat)}")           # False
print(f"  Is whiskers a Cat? {isinstance(whiskers, Cat)}")     # True
print(f"  Is whiskers an Animal? {isinstance(whiskers, Animal)}")  # True
print()

# issubclass checks
print("issubclass checks:")
print(f"  Is Dog a subclass of Animal? {issubclass(Dog, Animal)}")     # True
print(f"  Is Cat a subclass of Animal? {issubclass(Cat, Animal)}")     # True
print(f"  Is Dog a subclass of Cat? {issubclass(Dog, Cat)}")           # False
print(f"  Is Animal a subclass of Animal? {issubclass(Animal, Animal)}")  # True

# This is useful when you have a list of mixed objects:
print()
print("Mixed list:")
animals = [Dog("Rex", 2), Cat("Luna", 4), Dog("Max", 6), Cat("Milo", 1)]

for animal in animals:
    if isinstance(animal, Dog):
        print(f"  {animal.name}: {animal.bark()}")
    elif isinstance(animal, Cat):
        print(f"  {animal.name}: {animal.purr()}")


# ---- The inheritance chain ----
print()
print()
print("=== THE INHERITANCE CHAIN ===")
print()

# In Python, EVERY class ultimately inherits from "object"
# object --> Animal --> Dog
# object --> Animal --> Cat
# object --> Vehicle --> Car

# You can see a class's parent(s):
print(f"Dog's parent classes: {Dog.__bases__}")         # (Animal,)
print(f"Animal's parent classes: {Animal.__bases__}")   # (object,)
print(f"Car's parent classes: {Car.__bases__}")         # (Vehicle,)

# MRO = Method Resolution Order (the lookup chain)
print(f"\nDog's MRO (where Python looks for methods):")
for cls in Dog.__mro__:
    print(f"  -> {cls.__name__}")
# Dog -> Animal -> object
# When you call buddy.eat(), Python looks:
# 1. Does Dog have eat()? No.
# 2. Does Animal have eat()? YES! Use it.


# ---- Practical example: Shape hierarchy ----
print()
print()
print("=== PRACTICAL EXAMPLE: SHAPES ===")
print()

import math

class Shape:
    """Base class for all shapes."""

    def __init__(self, color="black"):
        self.color = color

    def area(self):
        return 0  # Children will override this

    def describe(self):
        return f"A {self.color} {self.__class__.__name__} with area {self.area():.2f}"


class Rectangle(Shape):
    def __init__(self, width, height, color="black"):
        super().__init__(color)
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius, color="black"):
        super().__init__(color)
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Triangle(Shape):
    def __init__(self, base, height, color="black"):
        super().__init__(color)
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


# All shapes share describe() from Shape, but each calculates area() differently
shapes = [
    Rectangle(5, 3, "blue"),
    Circle(4, "red"),
    Triangle(6, 8, "green"),
]

for shape in shapes:
    print(f"  {shape.describe()}")


# --- WHAT JUST HAPPENED? ---
#
# 1. We saw the PROBLEM: without inheritance, similar classes have
#    lots of duplicated code (eat, sleep defined in every animal).
#
# 2. INHERITANCE lets a child class get all methods and attributes
#    from a parent class automatically.
#    class Dog(Animal): means "Dog inherits from Animal."
#
# 3. super().__init__() calls the parent's constructor.
#    "Set up the parent stuff first, then I'll add my own."
#
# 4. Child classes can ADD new methods and attributes
#    that don't exist in the parent (bark, fetch, purr).
#
# 5. isinstance() checks if an object IS a certain type.
#    A Dog instance IS also an Animal instance.
#
# 6. issubclass() checks if one class inherits from another.
#    Dog IS a subclass of Animal.
#
# 7. Python looks up methods through the MRO (Method Resolution Order):
#    child first, then parent, then grandparent, etc.


# --- KEY TAKEAWAYS ---
#
# 1. Inheritance = "IS A" relationship.
#    A Dog IS AN Animal. A Car IS A Vehicle.
#
# 2. Syntax: class Child(Parent):
#    The child automatically gets everything the parent has.
#
# 3. super().__init__() calls the parent's __init__.
#    ALWAYS call it in the child's __init__ (usually first line).
#
# 4. Children can:
#    - USE parent's methods as-is (buddy.eat())
#    - ADD their own new methods (buddy.bark())
#    - ADD their own new attributes (self.num_doors)
#    - OVERRIDE parent's methods (next lesson!)
#
# 5. isinstance(obj, Class) -- True if obj is that class or a child.
#    issubclass(ChildClass, ParentClass) -- True if it inherits.
#
# 6. Don't overuse inheritance! If the "IS A" relationship feels
#    forced, it's probably not the right tool. (More on this later.)


# --- TRY IT YOURSELF ---
#
# 1. Create a Person class with name, age, and introduce() method.
#    Then create a Student(Person) that adds school and grade.
#    Then create a Teacher(Person) that adds subject and years_experience.
#    Create one of each and call their methods.
#
# 2. Create a Phone class with brand, model, call(), text() methods.
#    Create a SmartPhone(Phone) that adds apps list, install_app(),
#    and take_photo() methods. Make sure to use super().__init__().
#
# 3. Using the Shape hierarchy above, add a Square class.
#    Hint: a Square IS A Rectangle with equal width and height.
#    Its __init__ should only take one "side" argument.
#
# 4. Create a list of 5 mixed animals (Dogs and Cats).
#    Loop through them and use isinstance() to call bark()
#    on dogs and purr() on cats.
