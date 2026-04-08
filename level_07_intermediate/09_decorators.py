# ============================================
# Level 7 - Lesson 9: Decorators
# ============================================
# Real-life analogy: GIFT WRAPPING.
#
# Imagine you have a plain gift box. Gift wrapping doesn't change
# what's inside — it ADDS something around it (pretty paper, a bow).
# You can even add multiple layers: tissue paper inside, wrapping
# paper outside, then a bow on top.
#
# A decorator is exactly that: it WRAPS a function to add extra
# behavior — without changing the original function's code.
# Want to log every time a function is called? Wrap it.
# Want to measure how long it takes? Wrap it.
# Want to check permissions first? Wrap it.
#
# What you'll learn:
# - Functions are objects (can be passed around)
# - Functions inside functions (closures)
# - What decorators do and how they work
# - The @decorator syntax
# - Practical examples: logging, timing
# - functools.wraps — preserving function identity
# ============================================


# ============================================
# PART 1: Functions Are Objects
# ============================================

print("=" * 50)
print("PART 1: Functions are objects")
print("=" * 50)

# In Python, functions are just objects — like strings or numbers.
# You can assign them to variables, pass them to other functions,
# and return them from functions.

def greet(name):
    return f"Hello, {name}!"

# --- Assign a function to a variable ---
say_hi = greet                      # No parentheses! We're not calling it.
print(say_hi("Alice"))              # "Hello, Alice!"
print(f"Same function? {say_hi is greet}")  # True

# --- Pass a function to another function ---
def apply_twice(func, value):
    """Call func on value, then call func on the result."""
    return func(func(value))

def add_exclamation(text):
    return text + "!"

result = apply_twice(add_exclamation, "Hello")
print(f"Applied twice: {result}")   # "Hello!!"

# --- WHAT JUST HAPPENED? ---
# We treated functions like any other value — assigning them to
# variables and passing them as arguments. This is the foundation
# of decorators.


# ============================================
# PART 2: Functions Inside Functions (Closures)
# ============================================

print("\n" + "=" * 50)
print("PART 2: Functions inside functions")
print("=" * 50)

# You can define a function INSIDE another function.
# The inner function can "remember" variables from the outer function.
# This is called a CLOSURE.

def make_greeter(greeting):
    """Create a customized greeting function."""
    def greeter(name):
        return f"{greeting}, {name}!"   # Uses 'greeting' from outer function
    return greeter                       # Return the inner function

hello_greeter = make_greeter("Hello")
hey_greeter = make_greeter("Hey")

print(hello_greeter("Alice"))       # "Hello, Alice!"
print(hey_greeter("Bob"))           # "Hey, Bob!"

# --- WHAT JUST HAPPENED? ---
# make_greeter("Hello") created a function that remembers "Hello".
# make_greeter("Hey") created a DIFFERENT function that remembers "Hey".
# Each inner function "closes over" the variables it needs.
# That's why it's called a "closure"!

# --- Another example: multiplier factory ---
def make_multiplier(factor):
    def multiplier(number):
        return number * factor
    return multiplier

double = make_multiplier(2)
triple = make_multiplier(3)

print(f"double(5) = {double(5)}")   # 10
print(f"triple(5) = {triple(5)}")   # 15


# ============================================
# PART 3: Your First Decorator (The Manual Way)
# ============================================

print("\n" + "=" * 50)
print("PART 3: Your first decorator (manual)")
print("=" * 50)

# A decorator is a function that:
# 1. Takes a function as input
# 2. Creates a new "wrapper" function that adds behavior
# 3. Returns the wrapper

def loud_decorator(func):
    """A decorator that announces when a function is called."""
    def wrapper(*args, **kwargs):
        print(f">>> CALLING {func.__name__}()")
        result = func(*args, **kwargs)       # Call the original function
        print(f"<<< {func.__name__}() FINISHED")
        return result
    return wrapper

# --- Using the decorator manually ---
def say_hello(name):
    print(f"Hello, {name}!")

# Wrap the function:
say_hello = loud_decorator(say_hello)

# Now when we call say_hello, it's actually calling the wrapper:
say_hello("Alice")

# --- WHAT JUST HAPPENED? ---
# 1. loud_decorator(say_hello) received our original function
# 2. It created "wrapper" — a new function that:
#    a. Prints a message BEFORE calling say_hello
#    b. Calls the original say_hello
#    c. Prints a message AFTER say_hello finishes
# 3. It returned "wrapper"
# 4. We replaced say_hello with the wrapper
# Now calling say_hello() actually calls wrapper(), which calls
# the original say_hello inside!


# ============================================
# PART 4: The @ Syntax (Syntactic Sugar)
# ============================================

print("\n" + "=" * 50)
print("PART 4: The @ decorator syntax")
print("=" * 50)

# Writing "func = decorator(func)" is tedious.
# Python gives us a shortcut: the @ symbol!

# These two are IDENTICAL:

# --- Manual way ---
# def say_goodbye(name):
#     print(f"Goodbye, {name}!")
# say_goodbye = loud_decorator(say_goodbye)

# --- @ syntax (much cleaner!) ---
@loud_decorator
def say_goodbye(name):
    print(f"Goodbye, {name}!")

# The @loud_decorator line automatically wraps say_goodbye
say_goodbye("Bob")

# --- WHAT JUST HAPPENED? ---
# @loud_decorator above a function definition is EXACTLY the same as:
# say_goodbye = loud_decorator(say_goodbye)
# It's just easier to read!


# ============================================
# PART 5: Practical Example — Logging Decorator
# ============================================

print("\n" + "=" * 50)
print("PART 5: Logging decorator")
print("=" * 50)

import datetime

def log_call(func):
    """Log every time a function is called, with its arguments."""
    def wrapper(*args, **kwargs):
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        args_str = ", ".join([repr(a) for a in args])
        kwargs_str = ", ".join([f"{k}={v!r}" for k, v in kwargs.items()])
        all_args = ", ".join(filter(None, [args_str, kwargs_str]))

        print(f"[{timestamp}] Calling {func.__name__}({all_args})")
        result = func(*args, **kwargs)
        print(f"[{timestamp}] {func.__name__} returned {result!r}")
        return result
    return wrapper

@log_call
def add(a, b):
    return a + b

@log_call
def greet_person(name, greeting="Hello"):
    return f"{greeting}, {name}!"

add(3, 5)
print()
greet_person("Alice", greeting="Hi")


# ============================================
# PART 6: Practical Example — Timing Decorator
# ============================================

print("\n" + "=" * 50)
print("PART 6: Timing decorator")
print("=" * 50)

import time

def timer(func):
    """Measure how long a function takes to run."""
    def wrapper(*args, **kwargs):
        start = time.perf_counter()       # Start the stopwatch
        result = func(*args, **kwargs)    # Run the function
        end = time.perf_counter()         # Stop the stopwatch
        elapsed = end - start
        print(f"  {func.__name__} took {elapsed:.6f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    """Simulate a slow operation."""
    total = sum(range(1_000_000))
    return total

@timer
def fast_function():
    """A quick operation."""
    return 42

print("Running slow function:")
result = slow_function()
print(f"  Result: {result}")

print("\nRunning fast function:")
result = fast_function()
print(f"  Result: {result}")


# ============================================
# PART 7: functools.wraps — Preserving Identity
# ============================================

print("\n" + "=" * 50)
print("PART 7: functools.wraps")
print("=" * 50)

# There's a problem with our decorators: they hide the original
# function's name and docstring!

def bad_decorator(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@bad_decorator
def my_function():
    """This function does something important."""
    pass

print(f"Name: {my_function.__name__}")          # "wrapper" (WRONG!)
print(f"Docstring: {my_function.__doc__}")       # None (LOST!)

# Fix: Use functools.wraps!
from functools import wraps

def good_decorator(func):
    @wraps(func)                                  # <-- This fixes it!
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@good_decorator
def my_function_v2():
    """This function does something important."""
    pass

print(f"\nWith @wraps:")
print(f"Name: {my_function_v2.__name__}")        # "my_function_v2" (CORRECT!)
print(f"Docstring: {my_function_v2.__doc__}")     # "This function does..." (PRESERVED!)

# --- WHAT JUST HAPPENED? ---
# @wraps(func) copies the original function's name, docstring, and
# other metadata onto the wrapper. ALWAYS use it in your decorators!


# ============================================
# PART 8: Decorators with Arguments
# ============================================

print("\n" + "=" * 50)
print("PART 8: Decorators with arguments")
print("=" * 50)

# What if you want @repeat(3) to repeat a function 3 times?
# You need an extra layer: a function that CREATES the decorator.

def repeat(n):
    """Decorator factory: creates a decorator that repeats n times."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for i in range(n):
                print(f"  (Call {i + 1} of {n})")
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def say_hi():
    print("  Hi there!")

print("Calling say_hi (repeated 3 times):")
say_hi()

# --- WHAT JUST HAPPENED? ---
# repeat(3) returns a decorator configured to repeat 3 times.
# @repeat(3) is like: decorator = repeat(3), then say_hi = decorator(say_hi)
# It's a function that returns a function that returns a function!
# Three layers deep — but each layer is simple.


# ============================================
# PART 9: Stacking Multiple Decorators
# ============================================

print("\n" + "=" * 50)
print("PART 9: Stacking decorators")
print("=" * 50)

# You can apply MULTIPLE decorators to one function.
# They wrap from bottom to top (closest to the function first).

def bold(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return f"<b>{func(*args, **kwargs)}</b>"
    return wrapper

def italic(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return f"<i>{func(*args, **kwargs)}</i>"
    return wrapper

@bold
@italic
def format_text(text):
    return text

result = format_text("Hello World")
print(f"Stacked: {result}")
# <b><i>Hello World</i></b>
# italic wraps first (closest to function), then bold wraps that

# Equivalent to: format_text = bold(italic(format_text))
# Like gift wrapping: tissue paper first (italic), then wrapping paper (bold)


# ============================================
# PART 10: Practical Example — Retry Decorator
# ============================================

print("\n" + "=" * 50)
print("PART 10: Retry decorator")
print("=" * 50)

import random

def retry(max_attempts=3, exceptions=(Exception,)):
    """Retry a function if it raises specific exceptions."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    print(f"  Attempt {attempt} failed: {e}")
                    if attempt == max_attempts:
                        print(f"  All {max_attempts} attempts failed!")
                        raise
            # Should not reach here, but just in case
            return None
        return wrapper
    return decorator

@retry(max_attempts=5, exceptions=(ValueError,))
def unreliable_function():
    """A function that randomly fails."""
    if random.random() < 0.7:       # 70% chance of failure
        raise ValueError("Random failure!")
    return "Success!"

try:
    result = unreliable_function()
    print(f"  Result: {result}")
except ValueError:
    print("  Function failed after all retries.")


# ============================================
# PART 11: Common Built-in Decorators
# ============================================

print("\n" + "=" * 50)
print("PART 11: Common built-in decorators")
print("=" * 50)

# Python has some built-in decorators you'll encounter:

print("""
  @staticmethod     - Method that doesn't need self (class-level)
  @classmethod      - Method that receives the class, not instance
  @property         - Makes a method act like an attribute
  @functools.wraps  - Preserves function identity in decorators
  @functools.lru_cache  - Caches function results (memoization)
""")

# --- Example: @property ---
class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def area(self):
        """Calculate area — but access it like an attribute!"""
        import math
        return math.pi * self._radius ** 2

c = Circle(5)
print(f"Circle area: {c.area:.2f}")    # No parentheses needed!

# --- Example: @functools.lru_cache ---
from functools import lru_cache

@lru_cache(maxsize=128)
def fibonacci(n):
    """Fibonacci with automatic caching."""
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(f"fibonacci(30) = {fibonacci(30)}")   # Fast because of caching!
print(f"Cache info: {fibonacci.cache_info()}")


# ============================================
# --- KEY TAKEAWAYS ---
# ============================================
# 1. Functions are OBJECTS — they can be passed around and returned
# 2. CLOSURES: inner functions that remember outer variables
# 3. A DECORATOR wraps a function to add behavior (without changing it)
# 4. @decorator is shorthand for: func = decorator(func)
# 5. Always use @functools.wraps to preserve function identity
# 6. Decorators can take arguments (needs an extra layer)
# 7. Multiple decorators stack (bottom to top)
# 8. Common uses: logging, timing, retrying, caching, auth checks
#
# The gift wrapping analogy:
# - Original function = the gift inside the box
# - Decorator = the wrapping paper (adds beauty without changing the gift)
# - @wraps = the gift tag (so you still know what's inside)
# - Stacking decorators = tissue paper + wrapping paper + bow
# ============================================


# ============================================
# --- TRY IT YOURSELF ---
# ============================================
# Exercise 1: Write a decorator called "debug" that prints the
#             function name, arguments, and return value.
#
# Exercise 2: Write a "require_positive" decorator that checks
#             if all numeric arguments are positive, raising
#             ValueError if not.
#
# Exercise 3: Write a "cache" decorator that remembers results
#             for previously seen arguments (like a simple lru_cache).
#
# Exercise 4: Write a "slow_down" decorator that adds a 1-second
#             delay before each function call (useful for rate limiting).
# ============================================
