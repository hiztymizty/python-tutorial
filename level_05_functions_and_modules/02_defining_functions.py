# ============================================
# Level 5 - Lesson 2: Defining Functions
# ============================================
# Real-life analogy: Writing a recipe card. You pick a name for the
# recipe ("Scrambled Eggs"), write down the steps, and put the card
# in your recipe box. The food doesn't cook itself when you write
# the card -- it only cooks when you DECIDE to follow the recipe.
#
# Same with functions: "def" writes the recipe card, and calling the
# function is when you actually cook!
#
# What you'll learn:
# - The `def` keyword
# - Function naming rules (snake_case, descriptive verbs)
# - Calling a function
# - Functions with no parameters
# - Functions that print vs functions that return
# - The flow: define first, call later
# ============================================


# --- THE CODE ---

# ---- The "def" keyword ----
# "def" is short for "define". It tells Python:
# "I'm about to describe a new function."

def say_hello():
    print("Hello, world!")

# That's it! We just created (defined) a function.
# But NOTHING happened yet. The recipe card is written,
# but we haven't started cooking.


# ---- Calling a function ----
# To actually RUN the function, we "call" it by typing its
# name followed by parentheses:

print("--- Calling say_hello() ---")
say_hello()    # This runs the code inside the function
say_hello()    # We can call it again!
say_hello()    # And again!


# ---- Function naming rules ----
print("\n--- Function naming examples ---")

# GOOD names (snake_case, descriptive verbs):
def calculate_tax():
    print("Calculating tax...")

def send_email():
    print("Sending email...")

def get_user_name():
    print("Getting user name...")

def is_valid_age():
    print("Checking if age is valid...")

# BAD names (avoid these):
# def CalculateTax():      # Don't use CamelCase (that's for classes)
# def x():                 # Too vague -- what does "x" do?
# def doStuff():           # Not snake_case, not descriptive
# def calculate tax():     # Spaces are NOT allowed in function names!

# Rules for function names:
# 1. Use snake_case (lowercase words separated by underscores)
# 2. Start with a verb when possible (get_, calculate_, is_, has_, send_)
# 3. Be descriptive -- someone reading your code should know what it does
# 4. Can contain letters, numbers, underscores (but can't START with a number)

calculate_tax()
send_email()


# ---- Functions with no parameters ----
print("\n--- Functions with no parameters ---")

def print_separator():
    print("-" * 40)

def show_menu():
    print("1. Start Game")
    print("2. Load Game")
    print("3. Settings")
    print("4. Quit")

print_separator()
show_menu()
print_separator()


# ---- Functions that just PRINT ----
print("\n--- Functions that PRINT ---")

def display_welcome():
    print("*" * 30)
    print("*   Welcome to My Program!  *")
    print("*" * 30)

display_welcome()

# This function SHOWS something on screen, but it doesn't
# give you a VALUE back to use later.


# ---- Functions that RETURN ----
print("\n--- Functions that RETURN ---")

def get_greeting():
    return "Hello, welcome back!"

# The function gives us a value we can STORE and USE:
message = get_greeting()
print(message)
print(f"The message has {len(message)} characters")


# ---- Print vs Return: The key difference ----
print("\n--- Print vs Return: THE DIFFERENCE ---")

def print_sum():
    """This function PRINTS the sum -- you can see it but can't use it."""
    print(5 + 3)

def return_sum():
    """This function RETURNS the sum -- you can store and use it."""
    return 5 + 3

# Watch what happens:
print("Calling print_sum():")
result1 = print_sum()      # Shows "8" on screen
print(f"result1 = {result1}")  # But result1 is None!

print("\nCalling return_sum():")
result2 = return_sum()     # Nothing shows on screen...
print(f"result2 = {result2}")  # But result2 is 8!

# Think of it this way:
# - print() is like SHOUTING the answer out loud (everyone hears it,
#   but it vanishes into the air)
# - return is like HANDING the answer to someone on a piece of paper
#   (they can keep it and use it later)


# ---- The flow: define FIRST, call LATER ----
print("\n--- Define first, call later ---")

# This works:
def greet():
    print("Hi there!")

greet()  # Python already knows about greet

# This would NOT work (don't uncomment, it will crash):
# broken_greet()      # Python doesn't know this function yet!
#
# def broken_greet():
#     print("This will never run")

# Python reads your code from top to bottom.
# If you try to call a function BEFORE defining it,
# Python will say: "I don't know what that is!"


# ---- Multiple functions working together ----
print("\n--- Multiple functions working together ---")

def print_header(title):
    print("=" * 40)
    print(f"  {title}")
    print("=" * 40)

def print_footer():
    print("-" * 40)
    print("  Thank you for reading!")
    print("-" * 40)

# Using them together to create a nice display:
print_header("My First Program")
print("  This is the content of my program.")
print("  Functions make it look so neat!")
print_footer()


# --- WHAT JUST HAPPENED? ---
#
# def say_hello():
# ^   ^          ^
# |   |          |
# |   |          +-- Parentheses (empty = no parameters) + colon
# |   +-- The function's name
# +-- The keyword that means "I'm defining a function"
#
#     print("Hello, world!")
#     ^
#     +-- Indented! Everything indented under "def" is INSIDE the function.
#         (Just like the body of an if-statement or a for-loop.)
#
# say_hello()
# ^         ^
# |         +-- Parentheses = "run this function NOW"
# +-- The function's name
#
# Key insight: Defining a function does NOT run it.
# It's like writing a recipe card -- the food isn't cooked until
# you actually decide to follow the recipe.
#
# The difference between print and return:
# - print() displays text on the screen (for humans to see)
# - return sends a value BACK to wherever the function was called
#   (for your code to use)


# --- KEY TAKEAWAYS ---
# 1. Use "def" to define a function: def function_name():
# 2. The function body must be indented (just like if/for/while).
# 3. Name functions with snake_case and descriptive verbs.
# 4. Defining a function does NOT run it -- you must CALL it.
# 5. print() shows output on screen; return gives a value back.
# 6. Always define a function BEFORE you call it (top to bottom).


# --- TRY IT YOURSELF ---
# Challenge 1: Create a function called "show_my_info" that prints
#              your name, age, and favorite hobby on separate lines.
#              Call it 3 times.
#
# Challenge 2: Create two functions:
#              - one called "print_square_area" that PRINTS the area
#                of a 5x5 square
#              - one called "get_square_area" that RETURNS the area
#              Try storing the result of each in a variable. What's
#              the difference?
#
# Challenge 3: Create a function called "draw_box" that prints a
#              box made of asterisks, like:
#              *****
#              *   *
#              *   *
#              *****
