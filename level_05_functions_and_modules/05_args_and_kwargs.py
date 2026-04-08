# ============================================
# Level 5 - Lesson 5: *args and **kwargs
# ============================================
# Real-life analogy:
# *args is like a BUFFET -- take as many dishes as you want.
#   You don't have to decide in advance how many plates you'll fill.
#
# **kwargs is like a CUSTOM ORDER FORM -- fill in whichever fields
#   you want by name: color="red", size="large", gift_wrap=True.
#
# Both let you create flexible functions that accept ANY number
# of inputs!
#
# What you'll learn:
# - *args: accept any number of positional arguments
# - **kwargs: accept any number of keyword arguments
# - Using them together
# - When and why to use them
# - Real-world examples
# ============================================


# --- THE CODE ---

# ---- The problem: fixed number of parameters ----
print("--- The problem ---\n")

def add_two(a, b):
    return a + b

def add_three(a, b, c):
    return a + b + c

print(f"add_two(1, 2) = {add_two(1, 2)}")
print(f"add_three(1, 2, 3) = {add_three(1, 2, 3)}")

# What if we want to add 4 numbers? 5? 100?
# Do we write add_four, add_five, add_hundred? No way!


# ---- *args to the rescue! ----
print("\n--- *args: accept ANY number of arguments ---\n")

def add_all(*args):
    print(f"  args = {args}")        # args is a TUPLE of all arguments
    print(f"  type = {type(args)}")
    return sum(args)

print(f"add_all(1, 2) = {add_all(1, 2)}")
print(f"add_all(1, 2, 3, 4, 5) = {add_all(1, 2, 3, 4, 5)}")
print(f"add_all(10) = {add_all(10)}")
print(f"add_all() = {add_all()}")  # Zero arguments is fine too!

# The * (star/asterisk) before "args" tells Python:
# "Collect ALL positional arguments into a tuple called args."
# The name "args" is just a convention -- you could call it anything:
# *numbers, *items, *values -- but "args" is the tradition.


# ---- Looping through *args ----
print("\n--- Looping through *args ---\n")

def greet_everyone(*names):
    for name in names:
        print(f"Hello, {name}!")

greet_everyone("Alice", "Bob", "Charlie")
print()
greet_everyone("Diana")


# ---- Mixing regular parameters with *args ----
print("\n--- Regular parameters + *args ---\n")

def introduce(greeting, *names):
    for name in names:
        print(f"{greeting}, {name}!")

introduce("Good morning", "Alice", "Bob", "Charlie")
print()
introduce("Hey there", "Diana")

# The regular parameter (greeting) takes the first argument.
# *args collects everything else.


# ---- **kwargs: keyword arguments ----
print("\n--- **kwargs: accept ANY keyword arguments ---\n")

def print_info(**kwargs):
    print(f"  kwargs = {kwargs}")       # kwargs is a DICTIONARY
    print(f"  type = {type(kwargs)}")
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

print_info(name="Alice", age=25, city="New York")
print()
print_info(color="blue", size="large")

# The ** (double star) before "kwargs" tells Python:
# "Collect ALL keyword arguments into a dictionary called kwargs."
# Like *args, the name "kwargs" is just a convention.


# ---- Practical example with **kwargs ----
print("\n--- Building a profile with **kwargs ---\n")

def create_profile(name, **details):
    profile = f"Profile: {name}\n"
    for key, value in details.items():
        # Replace underscores with spaces for nice display
        nice_key = key.replace("_", " ").title()
        profile += f"  {nice_key}: {value}\n"
    return profile

print(create_profile("Alice", age=25, city="New York", job="developer"))
print(create_profile("Bob", hobby="guitar", favorite_food="pizza"))


# ---- Using *args and **kwargs TOGETHER ----
print("--- Using *args and **kwargs together ---\n")

def super_function(*args, **kwargs):
    print(f"Positional args: {args}")
    print(f"Keyword args: {kwargs}")

super_function(1, 2, 3, name="Alice", age=25)
print()
super_function("hello")
print()
super_function(color="red")


# ---- The order of parameters ----
print("\n--- The correct order of parameters ---\n")

# When mixing everything together, the order MUST be:
# 1. Regular parameters
# 2. *args
# 3. Parameters with defaults
# 4. **kwargs

def complete_example(required, *args, optional="default", **kwargs):
    print(f"required: {required}")
    print(f"args: {args}")
    print(f"optional: {optional}")
    print(f"kwargs: {kwargs}")

complete_example("hello", 1, 2, 3, optional="custom", extra="data")


# ---- Real-world examples ----
print("\n--- Real-world examples ---\n")

# Example 1: A flexible print function
def log_message(level, *messages):
    prefix = f"[{level.upper()}]"
    full_message = " ".join(str(m) for m in messages)
    print(f"{prefix} {full_message}")

log_message("info", "Server started on port", 8080)
log_message("error", "File not found:", "data.txt")
log_message("warning", "Memory usage is", 95, "percent")

# Example 2: A flexible HTML tag builder
print()

def make_tag(tag_name, content, **attributes):
    attrs = ""
    for key, value in attributes.items():
        # Convert class_ to class (since "class" is a Python keyword)
        key = key.rstrip("_")
        attrs += f' {key}="{value}"'
    return f"<{tag_name}{attrs}>{content}</{tag_name}>"

print(make_tag("p", "Hello, world!"))
print(make_tag("a", "Click me", href="https://python.org"))
print(make_tag("div", "Content", class_="container", id="main"))

# Example 3: Calculate statistics
print()

def stats(*numbers):
    if not numbers:
        return "No numbers provided!"
    return {
        "count": len(numbers),
        "sum": sum(numbers),
        "average": sum(numbers) / len(numbers),
        "min": min(numbers),
        "max": max(numbers)
    }

result = stats(10, 20, 30, 40, 50)
for key, value in result.items():
    print(f"  {key}: {value}")


# ---- Unpacking with * and ** ----
print("\n--- Bonus: unpacking into function calls ---\n")

def add_three_nums(a, b, c):
    return a + b + c

# You can UNPACK a list/tuple into positional arguments with *
numbers = [10, 20, 30]
print(f"add_three_nums(*[10, 20, 30]) = {add_three_nums(*numbers)}")

# You can UNPACK a dictionary into keyword arguments with **
info = {"a": 100, "b": 200, "c": 300}
print(f"add_three_nums(**dict) = {add_three_nums(**info)}")


# --- WHAT JUST HAPPENED? ---
#
# *args collects extra POSITIONAL arguments into a TUPLE:
#   def func(*args):  --> args = (1, 2, 3)
#   func(1, 2, 3)
#
# **kwargs collects extra KEYWORD arguments into a DICTIONARY:
#   def func(**kwargs):  --> kwargs = {"name": "Alice", "age": 25}
#   func(name="Alice", age=25)
#
# The buffet analogy (*args):
#   You go to a buffet and put items on your plate.
#   The plate (tuple) holds whatever you took -- could be 1 item
#   or 20 items. The buffet doesn't care how many you take.
#
# The custom order form analogy (**kwargs):
#   You fill out a form with labeled fields.
#   Name: Alice, Color: Blue, Size: Large
#   The form (dictionary) holds whatever fields you filled in.
#
# Unpacking (* and **) is the reverse:
#   *list  --> spreads a list into separate positional arguments
#   **dict --> spreads a dict into separate keyword arguments


# --- KEY TAKEAWAYS ---
# 1. *args collects any number of positional arguments into a tuple.
# 2. **kwargs collects any number of keyword arguments into a dictionary.
# 3. You can mix regular params, *args, and **kwargs (in that order).
# 4. The names "args" and "kwargs" are conventions, not requirements.
# 5. Use * to unpack a list into arguments; ** to unpack a dict.
# 6. Use *args when you don't know how many values will be passed.
# 7. Use **kwargs when you want flexible named options.


# --- TRY IT YOURSELF ---
# Challenge 1: Write a function "multiply_all" that takes any number
#              of numbers and returns their product (all multiplied).
#              multiply_all(2, 3, 4) should return 24.
#
# Challenge 2: Write a function "build_sentence" that takes a subject
#              and any number of verbs, and prints sentences like:
#              build_sentence("Cat", "runs", "jumps", "sleeps")
#              -> "Cat runs." "Cat jumps." "Cat sleeps."
#
# Challenge 3: Write a function "create_character" that takes a name
#              and any keyword arguments for character traits.
#              create_character("Hero", strength=10, speed=8, magic=5)
#              Should print a nice character sheet.
