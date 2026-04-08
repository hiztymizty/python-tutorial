# ============================================
# Level 6 - Lesson 9: Magic Methods (Dunder Methods)
# ============================================
# Real-life analogy: Teaching Python new tricks.
# By default, Python knows how to print, compare, and add
# numbers and strings. But it has NO IDEA what to do with
# YOUR custom objects. "How do I print a Pizza? How do I
# compare two Students? How do I add two Vectors?"
#
# Magic methods are your way of TEACHING Python how to
# interact with your custom objects. They're like writing
# an instruction manual so Python can use print(), ==, +,
# len(), and other built-in features with YOUR classes.
#
# What you'll learn:
# - What dunder (double underscore) methods are
# - __str__  -- human-readable string (what print() shows)
# - __repr__ -- developer-friendly string
# - __len__  -- make len() work on your objects
# - __eq__   -- compare objects with ==
# - __lt__, __gt__ -- compare with < and >
# - __add__  -- use + with your objects
# ============================================


# --- THE CODE ---

# ---- The problem: Python doesn't know how to handle your objects ----
print("=== THE PROBLEM ===")
print()

class BookBasic:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages


book = BookBasic("1984", "George Orwell", 328)
print(book)   # Ugly! Something like: <__main__.BookBasic object at 0x...>
# Python doesn't know HOW to display your Book.
# It just shows the memory address. Not helpful!

print()
print("Without magic methods, Python is lost:")
print("  print(book)       -->  ugly memory address")
print("  book1 == book2    -->  compares memory, not content")
print("  len(book)         -->  TypeError!")
print("  book1 + book2     -->  TypeError!")
print()
print("Let's fix ALL of this with magic methods!")


# ---- __str__: Human-readable string ----
print()
print()
print("=== __str__ (Human-Readable String) ===")
print()

# __str__ defines what print() shows.
# It should return a nice, clean string for humans to read.

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        """What print() and str() will show."""
        return f'"{self.title}" by {self.author} ({self.pages} pages)'


book1 = Book("1984", "George Orwell", 328)
book2 = Book("To Kill a Mockingbird", "Harper Lee", 281)

print(book1)  # Now it's beautiful!
print(book2)

# str() also uses __str__
print(f"I'm reading {book1}")


# ---- __repr__: Developer-friendly string ----
print()
print()
print("=== __repr__ (Developer-Friendly String) ===")
print()

# __repr__ is for DEVELOPERS (debugging, logging).
# It should ideally show how to recreate the object.
# When you type an object name in the Python shell, __repr__ is called.

class Book2:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        """For humans (print, f-strings)."""
        return f'"{self.title}" by {self.author}'

    def __repr__(self):
        """For developers (debugging, shell, logging)."""
        return f'Book2("{self.title}", "{self.author}", {self.pages})'


book = Book2("Dune", "Frank Herbert", 412)

print(f"str:  {str(book)}")    # Uses __str__
print(f"repr: {repr(book)}")   # Uses __repr__

# In a list, Python uses __repr__
books = [Book2("1984", "George Orwell", 328),
         Book2("Dune", "Frank Herbert", 412)]
print(f"\nList of books: {books}")  # Uses __repr__ for each item

# If __str__ is NOT defined, Python falls back to __repr__
# So always define __repr__ at minimum!


# ---- __len__: Make len() work with your objects ----
print()
print()
print("=== __len__ (Custom Length) ===")
print()

class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)

    def __len__(self):
        """Now len(playlist) returns the number of songs!"""
        return len(self.songs)

    def __str__(self):
        return f"Playlist '{self.name}' ({len(self)} songs)"


my_playlist = Playlist("Road Trip")
my_playlist.add_song("Bohemian Rhapsody")
my_playlist.add_song("Hotel California")
my_playlist.add_song("Stairway to Heaven")

print(f"Number of songs: {len(my_playlist)}")   # Works! Returns 3
print(my_playlist)

# bool() also uses __len__ -- an empty collection is False!
empty_playlist = Playlist("Empty")
print(f"\nIs my_playlist truthy? {bool(my_playlist)}")      # True (has songs)
print(f"Is empty_playlist truthy? {bool(empty_playlist)}")   # False (empty)


# ---- __eq__: Compare objects with == ----
print()
print()
print("=== __eq__ (Equality Comparison) ===")
print()

# Without __eq__, Python compares memory addresses (identity).
# Two objects with the SAME data are NOT equal by default!

class PointBasic:
    def __init__(self, x, y):
        self.x = x
        self.y = y


p1 = PointBasic(3, 4)
p2 = PointBasic(3, 4)
print(f"Without __eq__: p1 == p2 --> {p1 == p2}")  # False! Different objects


# Now with __eq__:
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        """Compare based on coordinates, not memory address."""
        if not isinstance(other, Point):
            return False
        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

    def __repr__(self):
        return f"Point({self.x}, {self.y})"


p1 = Point(3, 4)
p2 = Point(3, 4)
p3 = Point(1, 2)

print(f"With __eq__: p1 == p2 --> {p1 == p2}")  # True! Same coordinates
print(f"With __eq__: p1 == p3 --> {p1 == p3}")  # False! Different coordinates
print(f"With __eq__: p1 == 42 --> {p1 == 42}")  # False! Not even a Point


# ---- __lt__ and __gt__: Compare with < and > ----
print()
print()
print("=== __lt__ and __gt__ (Ordering) ===")
print()

class Student:
    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa

    def __str__(self):
        return f"{self.name} (GPA: {self.gpa})"

    def __repr__(self):
        return f"Student('{self.name}', {self.gpa})"

    def __eq__(self, other):
        if not isinstance(other, Student):
            return False
        return self.gpa == other.gpa

    def __lt__(self, other):
        """Less than: compare by GPA."""
        if not isinstance(other, Student):
            return NotImplemented
        return self.gpa < other.gpa

    def __gt__(self, other):
        """Greater than: compare by GPA."""
        if not isinstance(other, Student):
            return NotImplemented
        return self.gpa > other.gpa


alice = Student("Alice", 3.9)
bob = Student("Bob", 3.5)
carol = Student("Carol", 3.9)

print(f"alice > bob?   {alice > bob}")     # True (3.9 > 3.5)
print(f"bob < alice?   {bob < alice}")     # True (3.5 < 3.9)
print(f"alice == carol? {alice == carol}")  # True (same GPA)
print(f"bob > carol?   {bob > carol}")     # False (3.5 < 3.9)

# BONUS: with __lt__ defined, sorted() and min()/max() just work!
students = [Student("Alice", 3.9), Student("Bob", 3.5),
            Student("Carol", 4.0), Student("Dave", 3.2)]

sorted_students = sorted(students)
print(f"\nSorted by GPA: {sorted_students}")

print(f"Highest GPA: {max(students)}")
print(f"Lowest GPA: {min(students)}")


# ---- __add__: Use + with your objects ----
print()
print()
print("=== __add__ (Addition/Combining) ===")
print()

class Vector:
    """A 2D vector that supports + operator."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        """Add two vectors: Vector(1,2) + Vector(3,4) = Vector(4,6)."""
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return False
        return self.x == other.x and self.y == other.y


v1 = Vector(1, 2)
v2 = Vector(3, 4)
v3 = v1 + v2       # This calls v1.__add__(v2)

print(f"{v1} + {v2} = {v3}")

# You can even chain additions!
v4 = Vector(10, 20) + Vector(5, 5) + Vector(1, 1)
print(f"Chained: {v4}")

# Another example: combining Money
print()

class Money:
    """Money that knows how to add itself."""

    def __init__(self, dollars, cents=0):
        # Store everything as cents internally
        self._total_cents = dollars * 100 + cents

    @property
    def dollars(self):
        return self._total_cents // 100

    @property
    def cents(self):
        return self._total_cents % 100

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        total = self._total_cents + other._total_cents
        return Money(total // 100, total % 100)

    def __str__(self):
        return f"${self.dollars}.{self.cents:02d}"

    def __repr__(self):
        return f"Money({self.dollars}, {self.cents})"

    def __eq__(self, other):
        if not isinstance(other, Money):
            return False
        return self._total_cents == other._total_cents

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self._total_cents < other._total_cents

    def __gt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self._total_cents > other._total_cents


price1 = Money(19, 99)
price2 = Money(5, 50)
price3 = Money(3, 75)

total = price1 + price2 + price3
print(f"{price1} + {price2} + {price3} = {total}")
print(f"Is {price1} > {price2}? {price1 > price2}")


# ---- Complete example: bringing it all together ----
print()
print()
print("=== COMPLETE EXAMPLE: ShoppingItem ===")
print()

class ShoppingItem:
    """A shopping item that works with all Python operations."""

    def __init__(self, name, price, quantity=1):
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        """Human-readable: for print() and f-strings."""
        total = self.price * self.quantity
        return f"{self.name} x{self.quantity} = ${total:.2f}"

    def __repr__(self):
        """Developer-friendly: for debugging."""
        return f"ShoppingItem('{self.name}', {self.price}, {self.quantity})"

    def __len__(self):
        """Length = quantity of this item."""
        return self.quantity

    def __eq__(self, other):
        """Two items are equal if they have the same name and price."""
        if not isinstance(other, ShoppingItem):
            return False
        return self.name == other.name and self.price == other.price

    def __lt__(self, other):
        """Compare by total cost."""
        if not isinstance(other, ShoppingItem):
            return NotImplemented
        return (self.price * self.quantity) < (other.price * other.quantity)

    def __gt__(self, other):
        """Compare by total cost."""
        if not isinstance(other, ShoppingItem):
            return NotImplemented
        return (self.price * self.quantity) > (other.price * other.quantity)

    def __add__(self, other):
        """Add quantities of the same item together."""
        if not isinstance(other, ShoppingItem):
            return NotImplemented
        if self.name != other.name or self.price != other.price:
            raise ValueError(f"Can't add different items: {self.name} + {other.name}")
        return ShoppingItem(self.name, self.price, self.quantity + other.quantity)


# Using all our magic methods:
item1 = ShoppingItem("Coffee", 4.99, 2)
item2 = ShoppingItem("Sandwich", 8.50, 1)
item3 = ShoppingItem("Coffee", 4.99, 3)  # More coffee!

print(f"print(item1):  {item1}")          # __str__
print(f"repr(item1):   {repr(item1)}")    # __repr__
print(f"len(item1):    {len(item1)}")     # __len__ --> 2
print(f"item1 == item3: {item1 == item3}")  # __eq__ --> True (same name+price)
print(f"item1 < item2:  {item1 < item2}")   # __lt__ --> True ($9.98 < $8.50? No!)
print(f"item1 > item2:  {item1 > item2}")   # __gt__

# Adding same items together
combined_coffee = item1 + item3   # __add__
print(f"\nCombined: {combined_coffee}")  # Coffee x5

# Sorting works
items = [ShoppingItem("Candy", 1.50, 4),
         ShoppingItem("Steak", 15.99, 1),
         ShoppingItem("Bread", 3.99, 2)]
sorted_items = sorted(items)
print("\nSorted by total cost:")
for item in sorted_items:
    print(f"  {item}")


# ---- Quick reference: common magic methods ----
print()
print()
print("=== MAGIC METHODS QUICK REFERENCE ===")
print()
print("Method          Triggered by        Example")
print("-" * 55)
print("__str__(self)   print(), str()      print(my_obj)")
print("__repr__(self)  repr(), shell       repr(my_obj)")
print("__len__(self)   len()               len(my_obj)")
print("__eq__(self, o) ==                  obj1 == obj2")
print("__ne__(self, o) !=                  obj1 != obj2")
print("__lt__(self, o) <                   obj1 < obj2")
print("__gt__(self, o) >                   obj1 > obj2")
print("__le__(self, o) <=                  obj1 <= obj2")
print("__ge__(self, o) >=                  obj1 >= obj2")
print("__add__(self, o) +                  obj1 + obj2")
print("__sub__(self, o) -                  obj1 - obj2")
print("__mul__(self, o) *                  obj1 * obj2")
print("__bool__(self)  bool(), if obj:     if my_obj:")
print("__getitem__     []                  obj[key]")
print("__contains__    in                  item in obj")


# --- WHAT JUST HAPPENED? ---
#
# 1. Without magic methods, Python treats your objects as black boxes.
#    print() shows ugly memory addresses. ==, <, +, len() don't work.
#
# 2. __str__ teaches Python how to display your object for humans.
#    It's called by print() and str(). Make it clean and readable.
#
# 3. __repr__ teaches Python how to display your object for developers.
#    It's called by repr() and in lists. Show how to recreate the object.
#
# 4. __len__ teaches Python how to measure your object.
#    len(playlist) returns the number of songs.
#
# 5. __eq__ teaches Python how to compare your objects for equality.
#    Without it, == compares memory addresses (almost always wrong).
#
# 6. __lt__ and __gt__ teach Python how to ORDER your objects.
#    With __lt__, sorted(), min(), max() all work automatically!
#
# 7. __add__ teaches Python what + means for your objects.
#    Vector(1,2) + Vector(3,4) = Vector(4,6).
#
# 8. Magic methods are the "instruction manual" you write so Python
#    can use its built-in features with your custom classes.


# --- KEY TAKEAWAYS ---
#
# 1. Magic methods have double underscores: __name__
#    They are also called "dunder methods" (double-under).
#
# 2. You DEFINE them, but you rarely CALL them directly.
#    You define __str__, but you call print().
#    You define __add__, but you use +.
#
# 3. Always define __repr__. It's your debugging lifeline.
#    If __str__ is missing, Python falls back to __repr__.
#
# 4. Always define __eq__ if you want meaningful comparisons.
#    Otherwise == just checks if two variables point to the
#    same object in memory (almost never what you want).
#
# 5. Define __lt__ if you want sorting to work.
#    Python's sorted(), min(), max() all use __lt__.
#
# 6. Check isinstance() in your magic methods!
#    if not isinstance(other, MyClass): return NotImplemented
#    This prevents crashes when comparing with unrelated types.
#
# 7. You're not limited to these! There are magic methods for
#    -, *, /, [], in, iteration, context managers, and more.


# --- TRY IT YOURSELF ---
#
# 1. Create a Temperature class with a degrees attribute.
#    Add __str__ ("72F"), __eq__, __lt__, __gt__, and
#    __add__ (adding two temperatures adds the degrees).
#
# 2. Create a Playlist class with name and songs (list).
#    Add __str__, __repr__, __len__, __eq__ (equal if same songs),
#    and __add__ (combining two playlists creates a new one
#    with all songs from both).
#
# 3. Create a GradeBook class with student_name and grades (list).
#    Add __len__ (number of grades), __str__ (shows name and avg),
#    __lt__ and __gt__ (compare by average grade).
#    Test it with sorted() on a list of GradeBook objects.
#
# 4. Take any class you've built in previous lessons and add
#    at least __str__, __repr__, and __eq__ to it.
