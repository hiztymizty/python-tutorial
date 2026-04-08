# Python Cheatsheet

A quick reference for everything you will use in this course. Bookmark this page.

---

## Variables and Data Types

```python
# Creating variables (no special keyword needed)
name = "Alice"          # str   (text)
age = 25                # int   (whole number)
height = 5.7            # float (decimal number)
is_student = True       # bool  (True or False)
nothing = None          # NoneType (no value)

# Check the type of a variable
type(name)    # <class 'str'>
type(age)     # <class 'int'>

# Convert between types
int("42")       # 42        (string to int)
float("3.14")   # 3.14      (string to float)
str(100)        # "100"     (int to string)
bool(0)         # False     (0 is False, everything else is True)
list("abc")     # ['a', 'b', 'c']
```

---

## String Methods

```python
text = "Hello, World!"
```

| Method | What It Does | Example | Result |
|---|---|---|---|
| `.lower()` | All lowercase | `text.lower()` | `"hello, world!"` |
| `.upper()` | All uppercase | `text.upper()` | `"HELLO, WORLD!"` |
| `.title()` | Capitalize each word | `text.title()` | `"Hello, World!"` |
| `.strip()` | Remove whitespace from edges | `"  hi  ".strip()` | `"hi"` |
| `.lstrip()` | Remove whitespace from left | `"  hi  ".lstrip()` | `"hi  "` |
| `.rstrip()` | Remove whitespace from right | `"  hi  ".rstrip()` | `"  hi"` |
| `.replace(a, b)` | Replace `a` with `b` | `text.replace("World", "Python")` | `"Hello, Python!"` |
| `.split(sep)` | Split into a list | `"a,b,c".split(",")` | `["a", "b", "c"]` |
| `.join(list)` | Join a list into a string | `", ".join(["a", "b"])` | `"a, b"` |
| `.find(sub)` | Find position of substring (-1 if not found) | `text.find("World")` | `7` |
| `.count(sub)` | Count occurrences | `"hello".count("l")` | `2` |
| `.startswith(s)` | Check if starts with `s` | `text.startswith("Hello")` | `True` |
| `.endswith(s)` | Check if ends with `s` | `text.endswith("!")` | `True` |
| `.isdigit()` | Check if all characters are digits | `"123".isdigit()` | `True` |
| `.isalpha()` | Check if all characters are letters | `"abc".isalpha()` | `True` |
| `.center(w)` | Center the string in width `w` | `"hi".center(10)` | `"    hi    "` |
| `.zfill(w)` | Pad with zeros on the left | `"42".zfill(5)` | `"00042"` |

```python
# String slicing
word = "Python"
word[0]       # "P"       (first character)
word[-1]      # "n"       (last character)
word[0:3]     # "Pyt"     (characters 0, 1, 2)
word[2:]      # "thon"    (from index 2 to end)
word[:3]      # "Pyt"     (from start to index 3)
word[::-1]    # "nohtyP"  (reversed)

# String length
len("Hello")  # 5

# Check if substring exists
"Py" in "Python"  # True
```

---

## Number Operations

```python
# Arithmetic
10 + 3     # 13   addition
10 - 3     # 7    subtraction
10 * 3     # 30   multiplication
10 / 3     # 3.33 division (always returns float)
10 // 3    # 3    floor division (rounds down, returns int)
10 % 3     # 1    modulo (remainder)
10 ** 3    # 1000 exponent (power)

# Assignment shortcuts
x = 10
x += 5     # x is now 15   (same as x = x + 5)
x -= 3     # x is now 12
x *= 2     # x is now 24
x /= 4     # x is now 6.0

# Built-in number functions
abs(-5)          # 5       absolute value
round(3.14159, 2)# 3.14    round to 2 decimal places
min(1, 2, 3)     # 1       smallest value
max(1, 2, 3)     # 3       largest value
sum([1, 2, 3])   # 6       sum of a list

# Math module (import first)
import math
math.sqrt(16)    # 4.0     square root
math.floor(3.7)  # 3       round down
math.ceil(3.2)   # 4       round up
math.pi          # 3.14159...
```

---

## List Methods

```python
fruits = ["apple", "banana", "cherry"]
```

| Method | What It Does | Example | Result |
|---|---|---|---|
| `.append(x)` | Add item to end | `fruits.append("date")` | `["apple", "banana", "cherry", "date"]` |
| `.insert(i, x)` | Insert item at index `i` | `fruits.insert(1, "kiwi")` | `["apple", "kiwi", "banana", "cherry"]` |
| `.remove(x)` | Remove first occurrence of `x` | `fruits.remove("banana")` | `["apple", "cherry"]` |
| `.pop(i)` | Remove and return item at index `i` | `fruits.pop(1)` | returns `"banana"` |
| `.pop()` | Remove and return last item | `fruits.pop()` | returns `"cherry"` |
| `.clear()` | Remove all items | `fruits.clear()` | `[]` |
| `.index(x)` | Find index of first `x` | `fruits.index("banana")` | `1` |
| `.count(x)` | Count occurrences of `x` | `fruits.count("apple")` | `1` |
| `.sort()` | Sort the list (in place) | `fruits.sort()` | `["apple", "banana", "cherry"]` |
| `.sort(reverse=True)` | Sort in reverse | `fruits.sort(reverse=True)` | `["cherry", "banana", "apple"]` |
| `.reverse()` | Reverse the list (in place) | `fruits.reverse()` | `["cherry", "banana", "apple"]` |
| `.copy()` | Make a copy of the list | `new = fruits.copy()` | `["apple", "banana", "cherry"]` |
| `.extend(list)` | Add all items from another list | `fruits.extend(["fig", "grape"])` | `["apple", "banana", "cherry", "fig", "grape"]` |

```python
# List slicing (same as string slicing)
nums = [0, 1, 2, 3, 4, 5]
nums[1:4]     # [1, 2, 3]
nums[:3]      # [0, 1, 2]
nums[3:]      # [3, 4, 5]
nums[-2:]     # [4, 5]
nums[::2]     # [0, 2, 4]  (every other item)

# Useful functions
len(fruits)          # 3       number of items
sorted(fruits)       # returns new sorted list (original unchanged)
"apple" in fruits    # True    check if item exists
```

---

## Dictionary Methods

```python
person = {"name": "Alice", "age": 25, "city": "NYC"}
```

| Method | What It Does | Example | Result |
|---|---|---|---|
| `d[key]` | Get value (error if missing) | `person["name"]` | `"Alice"` |
| `d.get(key, default)` | Get value (default if missing) | `person.get("job", "N/A")` | `"N/A"` |
| `d[key] = value` | Set or update a value | `person["age"] = 26` | age is now 26 |
| `.keys()` | Get all keys | `person.keys()` | `dict_keys(["name", "age", "city"])` |
| `.values()` | Get all values | `person.values()` | `dict_values(["Alice", 25, "NYC"])` |
| `.items()` | Get all key-value pairs | `person.items()` | `dict_items([("name", "Alice"), ...])` |
| `.pop(key)` | Remove key and return value | `person.pop("city")` | `"NYC"` |
| `.update(d2)` | Merge another dict into this one | `person.update({"job": "dev"})` | adds `"job": "dev"` |
| `.setdefault(key, val)` | Set value only if key missing | `person.setdefault("age", 0)` | returns `25` (already exists) |
| `.clear()` | Remove all items | `person.clear()` | `{}` |
| `del d[key]` | Delete a key | `del person["age"]` | removes age |
| `key in d` | Check if key exists | `"name" in person` | `True` |

```python
# Looping through a dictionary
for key in person:
    print(key, person[key])

for key, value in person.items():
    print(f"{key}: {value}")
```

---

## Set Methods

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# Creating sets
empty_set = set()            # NOT {} (that makes an empty dict)
from_list = set([1, 2, 2, 3])  # {1, 2, 3}  (duplicates removed)

# Adding and removing
a.add(5)          # {1, 2, 3, 4, 5}
a.remove(5)       # {1, 2, 3, 4}    (error if not found)
a.discard(99)     # no error if not found
a.pop()           # removes and returns an arbitrary item

# Set operations
a | b              # {1, 2, 3, 4, 5, 6}   union
a & b              # {3, 4}                intersection
a - b              # {1, 2}                difference (in a but not in b)
a ^ b              # {1, 2, 5, 6}          symmetric difference

# Also available as methods
a.union(b)
a.intersection(b)
a.difference(b)
a.symmetric_difference(b)

# Checking
3 in a             # True
a.issubset(b)      # False
a.issuperset(b)    # False
```

---

## Tuple Operations

```python
# Tuples are like lists, but they CANNOT be changed after creation
point = (10, 20)
rgb = (255, 128, 0)
single = (42,)       # a tuple with one item needs a trailing comma

# Accessing items (same as lists)
point[0]             # 10
point[-1]            # 20

# Unpacking
x, y = point         # x = 10, y = 20

# Useful functions
len(point)           # 2
min(point)           # 10
max(point)           # 20
point.count(10)      # 1
point.index(20)      # 1

# Convert to/from list
list(point)          # [10, 20]
tuple([1, 2, 3])     # (1, 2, 3)
```

---

## Control Flow

### If / Elif / Else

```python
age = 18

if age < 13:
    print("Child")
elif age < 18:
    print("Teenager")
else:
    print("Adult")

# One-line (ternary) version
status = "Adult" if age >= 18 else "Minor"

# Comparison operators
#   ==    equal to
#   !=    not equal to
#   >     greater than
#   <     less than
#   >=    greater than or equal to
#   <=    less than or equal to

# Logical operators
#   and   both must be True
#   or    at least one must be True
#   not   flips True/False
```

### For Loop

```python
# Loop through a list
for fruit in ["apple", "banana", "cherry"]:
    print(fruit)

# Loop through a range of numbers
for i in range(5):          # 0, 1, 2, 3, 4
    print(i)

for i in range(2, 6):       # 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2):   # 0, 2, 4, 6, 8 (step by 2)
    print(i)

# Loop with index
for index, fruit in enumerate(["apple", "banana"]):
    print(index, fruit)    # 0 apple, 1 banana

# Loop through a dictionary
for key, value in person.items():
    print(key, value)
```

### While Loop

```python
count = 0
while count < 5:
    print(count)
    count += 1     # IMPORTANT: without this, the loop runs forever

# break -- exit the loop early
while True:
    answer = input("Type 'quit' to stop: ")
    if answer == "quit":
        break

# continue -- skip to the next iteration
for i in range(10):
    if i % 2 == 0:
        continue   # skip even numbers
    print(i)       # prints 1, 3, 5, 7, 9
```

---

## Functions

```python
# Basic function
def greet(name):
    return f"Hello, {name}!"

result = greet("Alice")   # "Hello, Alice!"

# Default parameter
def greet(name="World"):
    return f"Hello, {name}!"

greet()           # "Hello, World!"
greet("Bob")      # "Hello, Bob!"

# Multiple return values
def get_name():
    return "Alice", "Smith"

first, last = get_name()

# *args -- accept any number of positional arguments
def add_all(*args):
    return sum(args)

add_all(1, 2, 3)    # 6

# **kwargs -- accept any number of keyword arguments
def show_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

show_info(name="Alice", age=25)

# Lambda (small anonymous function)
double = lambda x: x * 2
double(5)   # 10

# Functions as arguments
numbers = [3, 1, 4, 1, 5]
sorted(numbers, key=lambda x: -x)   # [5, 4, 3, 1, 1]
```

---

## Classes

```python
# Basic class
class Dog:
    # Constructor -- runs when you create a new Dog
    def __init__(self, name, breed):
        self.name = name       # instance attribute
        self.breed = breed

    # Method
    def bark(self):
        return f"{self.name} says Woof!"

    # String representation
    def __str__(self):
        return f"{self.name} ({self.breed})"

# Create an instance (object)
my_dog = Dog("Rex", "Labrador")
my_dog.bark()         # "Rex says Woof!"
print(my_dog)         # "Rex (Labrador)"

# Inheritance -- make a new class based on an existing one
class Puppy(Dog):
    def __init__(self, name, breed, toy):
        super().__init__(name, breed)   # call parent constructor
        self.toy = toy

    def play(self):
        return f"{self.name} plays with {self.toy}!"

pup = Puppy("Buddy", "Beagle", "ball")
pup.bark()    # "Buddy says Woof!"   (inherited from Dog)
pup.play()    # "Buddy plays with ball!"

# Class variable (shared by all instances)
class Dog:
    species = "Canis familiaris"    # class variable

    def __init__(self, name):
        self.name = name            # instance variable

# Property (controlled access to an attribute)
class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def area(self):
        return 3.14159 * self._radius ** 2

c = Circle(5)
c.area    # 78.53975  (accessed like an attribute, no parentheses)
```

---

## File I/O

```python
# Write to a file
with open("output.txt", "w") as f:
    f.write("Hello, file!\n")
    f.write("Second line.\n")

# Read an entire file
with open("output.txt", "r") as f:
    content = f.read()
    print(content)

# Read line by line
with open("output.txt", "r") as f:
    for line in f:
        print(line.strip())   # strip() removes the newline character

# Read all lines into a list
with open("output.txt", "r") as f:
    lines = f.readlines()     # ["Hello, file!\n", "Second line.\n"]

# Append to a file (add to the end without erasing)
with open("output.txt", "a") as f:
    f.write("Third line.\n")

# File modes:
#   "r"  -- read (default)
#   "w"  -- write (overwrites the file)
#   "a"  -- append (adds to the end)
#   "x"  -- create (fails if file already exists)
#   "rb" -- read binary (for images, etc.)
#   "wb" -- write binary

# Working with JSON files
import json

# Write JSON
data = {"name": "Alice", "scores": [95, 87, 92]}
with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

# Read JSON
with open("data.json", "r") as f:
    data = json.load(f)
```

---

## Error Handling

```python
# Basic try/except
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Catch multiple exception types
try:
    num = int("abc")
except ValueError:
    print("That is not a number!")
except TypeError:
    print("Wrong type!")

# Catch any exception
try:
    risky_operation()
except Exception as e:
    print(f"Something went wrong: {e}")

# try / except / else / finally
try:
    f = open("data.txt", "r")
    content = f.read()
except FileNotFoundError:
    print("File not found!")
else:
    print("File read successfully!")   # runs ONLY if no error
finally:
    print("This always runs.")         # runs no matter what

# Raise your own error
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    return age

# Common exception types:
#   ValueError       -- wrong value (e.g., int("abc"))
#   TypeError        -- wrong type (e.g., "2" + 2)
#   KeyError         -- dictionary key not found
#   IndexError       -- list index out of range
#   FileNotFoundError -- file does not exist
#   ZeroDivisionError -- dividing by zero
#   AttributeError   -- object does not have that attribute
#   ImportError       -- module not found
#   NameError         -- variable not defined
```

---

## List Comprehensions

```python
# Basic: create a new list by transforming each item
squares = [x ** 2 for x in range(5)]
# [0, 1, 4, 9, 16]

# With a condition (filter)
evens = [x for x in range(10) if x % 2 == 0]
# [0, 2, 4, 6, 8]

# With transformation and condition
big_names = [name.upper() for name in ["alice", "bob", "charlie"] if len(name) > 3]
# ["ALICE", "CHARLIE"]

# Nested list comprehension
matrix = [[1, 2], [3, 4], [5, 6]]
flat = [num for row in matrix for num in row]
# [1, 2, 3, 4, 5, 6]

# Dictionary comprehension
word_lengths = {word: len(word) for word in ["hello", "world"]}
# {"hello": 5, "world": 5}

# Set comprehension
unique_lengths = {len(word) for word in ["hi", "hello", "hey"]}
# {2, 5, 3}
```

---

## Common Imports

```python
import os               # Work with files and folders
os.path.exists("file.txt")
os.listdir(".")
os.makedirs("new_folder", exist_ok=True)
os.getcwd()             # get current working directory

import sys              # System-related info
sys.version             # Python version
sys.argv                # command-line arguments

import json             # Work with JSON data
json.dumps(data)        # Python object -> JSON string
json.loads(json_string) # JSON string -> Python object

from datetime import datetime, timedelta
now = datetime.now()
today = now.strftime("%Y-%m-%d")     # "2026-01-15"
tomorrow = now + timedelta(days=1)

import random
random.randint(1, 10)      # random int between 1 and 10
random.choice(["a", "b"])  # random item from list
random.shuffle(my_list)    # shuffle list in place

import math
math.sqrt(16)       # 4.0
math.pi             # 3.14159...
math.factorial(5)   # 120

from collections import Counter, defaultdict
Counter("banana")    # Counter({'a': 3, 'n': 2, 'b': 1})

import time
time.sleep(2)        # pause for 2 seconds
start = time.time()  # current time in seconds
```

---

## F-string Formatting

```python
name = "Alice"
age = 25
pi = 3.14159

# Basic
f"My name is {name}"                  # "My name is Alice"

# Expressions inside braces
f"Next year I will be {age + 1}"       # "Next year I will be 26"

# Formatting numbers
f"{pi:.2f}"          # "3.14"         (2 decimal places)
f"{1000000:,}"       # "1,000,000"    (comma separator)
f"{0.85:.0%}"        # "85%"          (percentage)
f"{42:05d}"          # "00042"        (pad with zeros)

# Alignment
f"{'left':<10}"      # "left      "  (left-aligned, width 10)
f"{'right':>10}"     # "     right"  (right-aligned)
f"{'center':^10}"    # "  center  "  (centered)

# Debugging shortcut (shows variable name and value)
f"{name=}"           # "name='Alice'"
f"{age=}"            # "age=25"

# Multiline f-string
message = (
    f"Name: {name}\n"
    f"Age: {age}\n"
)
```

---

## Virtual Environments

A virtual environment is a separate space for each project's packages, so they do not interfere with each other.

```bash
# Create a virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Activate it (Mac/Linux)
source venv/bin/activate

# Your terminal prompt will now show (venv) at the beginning

# Install packages inside the virtual environment
pip install requests

# Deactivate (go back to normal)
deactivate

# Save your installed packages to a file
pip freeze > requirements.txt

# Install packages from a file (on another computer or fresh setup)
pip install -r requirements.txt
```

---

## Pip Commands

```bash
# Install a package
pip install package_name

# Install a specific version
pip install package_name==2.0.0

# Upgrade a package
pip install --upgrade package_name

# Uninstall a package
pip uninstall package_name

# Show installed packages
pip list

# Show info about a package
pip show package_name

# Save installed packages to a file
pip freeze > requirements.txt

# Install from requirements file
pip install -r requirements.txt

# Search for packages (use browser instead -- pip search is disabled)
# Go to https://pypi.org and search there
```
