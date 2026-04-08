# ============================================
# Level 5 - Lesson 6: Variable Scope
# ============================================
# Real-life analogy: Think of your house.
# - Your BEDROOM is your private space (local scope). Things in your
#   bedroom belong to YOU and only exist in that room.
# - The LIVING ROOM is shared space (global scope). Everyone in the
#   house can see and use things there.
#
# Variables work the same way. A variable created inside a function
# is "local" -- it only exists inside that function. A variable
# created outside all functions is "global" -- any function can see it.
#
# What you'll learn:
# - Local variables (inside a function)
# - Global variables (outside functions)
# - Why scope matters
# - The `global` keyword (and why to avoid it usually)
# - The LEGB rule explained simply
# ============================================


# --- THE CODE ---

# ---- Local variables ----
print("--- Local variables (inside a function) ---\n")

def make_greeting():
    message = "Hello from inside the function!"  # LOCAL variable
    print(message)

make_greeting()

# Try to access "message" outside the function:
# print(message)  # NameError: name 'message' is not defined!

# "message" was born inside the function and dies when the function ends.
# It's like a note you write in your bedroom -- nobody outside can see it.

def count_to_five():
    for i in range(1, 6):  # "i" is local to this function
        print(i, end=" ")
    print()

count_to_five()
# print(i)  # NameError! "i" doesn't exist out here.


# ---- Global variables ----
print("\n--- Global variables (outside functions) ---\n")

app_name = "My Cool App"  # GLOBAL variable -- created outside any function
version = "1.0"           # Another global variable

def show_app_info():
    # Functions CAN READ global variables:
    print(f"App: {app_name}")
    print(f"Version: {version}")

show_app_info()
print(f"App name from outside: {app_name}")  # Works here too!


# ---- The twist: local vs global with the same name ----
print("\n--- Same name, different scope ---\n")

color = "blue"  # Global variable

def paint_room():
    color = "red"  # LOCAL variable -- different from the global one!
    print(f"Inside function: color = {color}")  # red

paint_room()
print(f"Outside function: color = {color}")  # blue (unchanged!)

# The function created its OWN "color" variable. It didn't change
# the global one. They just happen to have the same name, like
# two different people both named "Alice".


# ---- Why scope matters ----
print("\n--- Why scope matters ---\n")

# Scope PROTECTS your variables from being accidentally changed.

total = 1000  # Your bank balance (global)

def buy_coffee():
    total = 5  # This is a LOCAL "total" -- NOT your bank balance!
    print(f"Coffee costs: ${total}")

buy_coffee()
print(f"Bank balance: ${total}")  # Still $1000! Safe!

# Without scope, every function could accidentally mess up your
# variables. Scope is like having separate rooms -- what happens
# in one room doesn't affect another.


# ---- Can a function CHANGE a global variable? ----
print("\n--- Trying to change a global variable ---\n")

counter = 0  # Global

def increment():
    # counter = counter + 1  # UnboundLocalError!
    # Python sees "counter =" and thinks you're making a LOCAL variable.
    # But then you try to read "counter" on the right side, which
    # doesn't exist locally yet. Confusion!
    pass

# The global keyword (use sparingly!):
def increment_global():
    global counter  # "I want to use the GLOBAL counter, not make a local one"
    counter = counter + 1
    print(f"Counter inside function: {counter}")

print(f"Counter before: {counter}")
increment_global()
increment_global()
increment_global()
print(f"Counter after: {counter}")


# ---- Why to AVOID the global keyword ----
print("\n--- Why 'global' is usually a bad idea ---\n")

# Using "global" makes your code harder to understand and debug.
# It's like giving everyone a key to your bedroom -- anyone can
# go in and move your stuff around.

# INSTEAD of using global, RETURN values and pass arguments:

# BAD (using global):
result_bad = 0

def add_bad(a, b):
    global result_bad
    result_bad = a + b

add_bad(5, 3)
print(f"Bad way: result_bad = {result_bad}")

# GOOD (using return):
def add_good(a, b):
    return a + b

result_good = add_good(5, 3)
print(f"Good way: result_good = {result_good}")

# The "good" version is:
# - Easier to understand (inputs go in, output comes out)
# - Easier to test
# - Doesn't have hidden side effects


# ---- The LEGB Rule ----
print("\n--- The LEGB Rule (how Python finds variables) ---\n")

# When you use a variable name, Python searches in this order:
# L - Local:     Inside the current function
# E - Enclosing: Inside any outer functions (for nested functions)
# G - Global:    At the top level of the file
# B - Built-in:  Python's built-in names (print, len, etc.)

# Python checks each level and uses the FIRST match it finds.

x = "I am global"  # G - Global

def outer():
    x = "I am enclosing"  # E - Enclosing

    def inner():
        x = "I am local"  # L - Local
        print(f"inner sees: {x}")

    inner()
    print(f"outer sees: {x}")

outer()
print(f"global sees: {x}")

# Think of it as asking for directions:
# 1. First ask someone in your room (Local)
# 2. Then ask someone in the hallway (Enclosing)
# 3. Then ask someone in the building lobby (Global)
# 4. Then ask the city information desk (Built-in)


# ---- LEGB in action: removing one level at a time ----
print("\n--- LEGB in action ---\n")

name = "Global Alice"

def outer_function():
    name = "Enclosing Bob"

    def inner_function():
        name = "Local Charlie"
        print(f"Inner sees: {name}")    # Local Charlie

    inner_function()
    print(f"Outer sees: {name}")        # Enclosing Bob

outer_function()
print(f"Module sees: {name}")           # Global Alice

# Now if we REMOVE the local variable from inner:
print()

def outer_function2():
    name2 = "Enclosing Bob"

    def inner_function2():
        # No local "name2" -- Python checks Enclosing next
        print(f"Inner sees: {name2}")   # Enclosing Bob

    inner_function2()

outer_function2()


# ---- Practical example: a score tracker ----
print("\n--- Practical example: clean scope usage ---\n")

def create_score_tracker():
    """Create a score tracker using functions and return values (no globals!)."""
    scores = []
    return scores

def add_score(scores, new_score):
    """Add a score to the list and return updated list."""
    scores.append(new_score)
    return scores

def get_average(scores):
    """Calculate and return the average score."""
    if not scores:
        return 0
    return sum(scores) / len(scores)

def show_report(scores):
    """Display a score report."""
    print(f"  Scores: {scores}")
    print(f"  Count: {len(scores)}")
    print(f"  Average: {get_average(scores):.1f}")
    if scores:
        print(f"  Best: {max(scores)}")
        print(f"  Worst: {min(scores)}")

# Using it -- no global variables needed!
my_scores = create_score_tracker()
add_score(my_scores, 85)
add_score(my_scores, 92)
add_score(my_scores, 78)
add_score(my_scores, 95)
show_report(my_scores)


# --- WHAT JUST HAPPENED? ---
#
# Variable scope is about WHERE a variable exists and who can see it.
#
# LOCAL variables:
#   - Created inside a function
#   - Only exist while the function is running
#   - Disappear when the function ends
#   - Like writing on a whiteboard in a meeting room -- erased after
#
# GLOBAL variables:
#   - Created outside all functions
#   - Exist for the entire program
#   - Any function can READ them (but not easily change them)
#   - Like a poster on the office wall -- everyone can see it
#
# The LEGB rule (Python's search order):
#   L: Local      (inside current function)
#   E: Enclosing  (inside outer function, for nested functions)
#   G: Global     (top level of the file)
#   B: Built-in   (Python's own names: print, len, int, etc.)
#
# The bedroom/living room analogy:
#   - Local = your bedroom (private, only you can see your stuff)
#   - Global = the living room (shared, everyone can see it)
#   - "global" keyword = giving someone your bedroom key (risky!)


# --- KEY TAKEAWAYS ---
# 1. Variables inside a function are LOCAL -- they don't exist outside.
# 2. Variables outside all functions are GLOBAL -- functions can READ them.
# 3. A local variable with the same name as a global one is SEPARATE.
# 4. The "global" keyword lets a function modify a global variable,
#    but avoid it -- use return values instead.
# 5. LEGB is the order Python searches for variables: Local, Enclosing,
#    Global, Built-in.
# 6. Good code passes data through parameters and return values, not
#    through global variables.


# --- TRY IT YOURSELF ---
# Challenge 1: Create a global variable "greeting" = "Hello". Write a
#              function that creates a local "greeting" = "Hi". Print
#              both inside and outside the function. Predict the output
#              before running!
#
# Challenge 2: Write a nested function example with 3 levels (global,
#              outer, inner) that each define a variable called "level".
#              Print "level" from each scope.
#
# Challenge 3: Rewrite this code to NOT use the global keyword:
#              total = 0
#              def add_to_total(n):
#                  global total
#                  total += n
#              (Hint: make the function return the new total instead)
