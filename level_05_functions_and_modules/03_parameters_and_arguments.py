# ============================================
# Level 5 - Lesson 3: Parameters and Arguments
# ============================================
# Real-life analogy: A recipe with ingredients. Some ingredients
# are REQUIRED (you can't make a cake without flour), and some
# are OPTIONAL with defaults (frosting -- if you don't specify,
# we'll use chocolate).
#
# Parameters are the ingredient slots in the recipe.
# Arguments are the actual ingredients you put in when you cook.
#
# What you'll learn:
# - Parameters (in the definition) vs arguments (when calling)
# - Positional arguments
# - Default parameter values
# - Keyword arguments
# ============================================


# --- THE CODE ---

# ---- Parameters vs Arguments ----
print("--- Parameters vs Arguments ---\n")

#        parameter (the slot)
#             |
def greet(name):
    print(f"Hello, {name}!")

#    argument (the actual value)
#              |
greet("Alice")
greet("Bob")
greet("Charlie")

# Think of it like a form:
# The BLANK FIELD on the form = parameter (name: ________)
# What you WRITE IN the blank  = argument (name: Alice   )


# ---- Multiple parameters ----
print("\n--- Multiple parameters ---\n")

def introduce(name, age, city):
    print(f"Hi, I'm {name}. I'm {age} years old and I live in {city}.")

introduce("Alice", 25, "New York")
introduce("Bob", 30, "London")
introduce("Charlie", 22, "Tokyo")


# ---- Positional arguments ----
print("\n--- Positional arguments (order matters!) ---\n")

def describe_pet(animal, name):
    print(f"I have a {animal} named {name}.")

# The ORDER of arguments matches the ORDER of parameters:
describe_pet("dog", "Buddy")     # animal="dog", name="Buddy"
describe_pet("cat", "Whiskers")  # animal="cat", name="Whiskers"

# Watch what happens if you mix up the order:
describe_pet("Buddy", "dog")     # Oops! "I have a Buddy named dog."
# The function doesn't know you made a mistake -- it just fills in
# the blanks in order. So ORDER MATTERS with positional arguments!


# ---- Default parameter values ----
print("\n--- Default parameter values ---\n")

# Sometimes you want a parameter to have a "default" value --
# an ingredient that's automatically included unless you say otherwise.

def make_coffee(size="medium", sugar=2, milk=True):
    milk_text = "with milk" if milk else "without milk"
    print(f"Making a {size} coffee with {sugar} sugar(s), {milk_text}.")

# Use all defaults:
make_coffee()

# Override some:
make_coffee("large")                    # large, 2 sugars, with milk
make_coffee("small", 0)                 # small, 0 sugars, with milk
make_coffee("large", 3, False)          # large, 3 sugars, no milk

# RULE: Parameters with defaults must come AFTER parameters without defaults.

def order_food(dish, quantity=1, drink="water"):
    print(f"Order: {quantity}x {dish} with {drink}")

order_food("pizza")                # 1x pizza with water
order_food("burger", 2)            # 2x burger with water
order_food("salad", 1, "juice")    # 1x salad with juice


# ---- Keyword arguments ----
print("\n--- Keyword arguments (order doesn't matter!) ---\n")

# Instead of relying on position, you can specify which parameter
# gets which value by NAME:

def create_profile(name, age, job, city):
    print(f"{name}, {age}, works as a {job} in {city}")

# Positional (order matters):
create_profile("Alice", 25, "developer", "Austin")

# Keyword arguments (order doesn't matter):
create_profile(name="Bob", city="Boston", age=30, job="designer")

# Mix positional and keyword (positional must come first!):
create_profile("Charlie", 28, city="Chicago", job="teacher")


# ---- Keyword arguments with defaults ----
print("\n--- Keyword args + defaults = super flexible ---\n")

def send_message(recipient, message, urgent=False, read_receipt=False):
    status = "URGENT " if urgent else ""
    receipt = " [receipt requested]" if read_receipt else ""
    print(f"{status}To {recipient}: {message}{receipt}")

# Just the required arguments:
send_message("Alice", "Hey!")

# Skip to the ones you want to change:
send_message("Bob", "Meeting at 3pm", urgent=True)
send_message("Charlie", "Please confirm", read_receipt=True)
send_message("Diana", "Emergency!", urgent=True, read_receipt=True)


# ---- Practical example: a flexible greeting ----
print("\n--- Practical example ---\n")

def greet_person(name, greeting="Hello", punctuation="!"):
    print(f"{greeting}, {name}{punctuation}")

greet_person("Alice")                                    # Hello, Alice!
greet_person("Bob", greeting="Good morning")             # Good morning, Bob!
greet_person("Charlie", punctuation="!!!")               # Hello, Charlie!!!
greet_person("Diana", greeting="Hey", punctuation="~")   # Hey, Diana~


# ---- Common mistakes ----
print("\n--- Common mistakes to avoid ---\n")

# MISTAKE 1: Default parameter before non-default
# def bad_function(name="Anonymous", age):   # SyntaxError!
#     print(name, age)
# Fix: put defaults LAST
def good_function(age, name="Anonymous"):
    print(f"{name} is {age}")

good_function(25)
good_function(30, "Bob")

# MISTAKE 2: Mutable default arguments (advanced but important!)
# def add_item(item, shopping_list=[]):  # DANGER! Shared list!
#     shopping_list.append(item)
#     return shopping_list
# Fix: use None as default
def add_item(item, shopping_list=None):
    if shopping_list is None:
        shopping_list = []
    shopping_list.append(item)
    return shopping_list

print(add_item("milk"))         # ['milk']
print(add_item("bread"))        # ['bread'] -- fresh list each time!


# --- WHAT JUST HAPPENED? ---
#
# def greet(name):          <-- "name" is a PARAMETER (a placeholder)
#     print(f"Hello, {name}!")
#
# greet("Alice")            <-- "Alice" is an ARGUMENT (the actual value)
#
# Parameters are like blank spaces on a form.
# Arguments are what you fill in.
#
# Three ways to pass arguments:
#
# 1. POSITIONAL: greet("Alice", 25)
#    - Matched by position (first arg -> first param, etc.)
#    - Order MATTERS
#
# 2. KEYWORD: greet(name="Alice", age=25)
#    - Matched by name
#    - Order DOESN'T matter
#
# 3. DEFAULT: def greet(name, greeting="Hello")
#    - If you don't provide a value, the default is used
#    - Lets you make flexible functions
#
# The recipe analogy:
#   def make_sandwich(bread, filling, sauce="mayo"):
#       Required: bread and filling (you MUST provide these)
#       Optional: sauce (defaults to mayo if you don't specify)


# --- KEY TAKEAWAYS ---
# 1. Parameters = blanks in the definition; Arguments = values when calling.
# 2. Positional arguments are matched by ORDER.
# 3. Keyword arguments are matched by NAME (order doesn't matter).
# 4. Default values let you make parameters optional.
# 5. Parameters with defaults must come AFTER those without.
# 6. Never use a mutable object (like a list) as a default value.


# --- TRY IT YOURSELF ---
# Challenge 1: Create a function "describe_book" that takes title,
#              author, and an optional genre (default: "fiction").
#              Call it 3 different ways.
#
# Challenge 2: Create a function "calculate_total" that takes a price,
#              a tax_rate (default 0.08), and a tip_rate (default 0.15).
#              Call it with just the price, then with custom tax and tip.
#
# Challenge 3: Create a function that takes a person's first_name,
#              last_name, and an optional middle_name (default None).
#              Print their full name (skip middle if None).
