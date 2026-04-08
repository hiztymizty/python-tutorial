# ============================================
# Level 1 - Lesson 6: How Python Reads Code
# ============================================
# Real-life analogy: Python reads your code like you follow a
# recipe. It starts at the FIRST step and goes to the LAST step,
# one at a time, from top to bottom. It never skips ahead, and it
# never goes backwards (unless you tell it to, which we will learn
# later). If it hits a step it does not understand, it stops and
# tells you something went wrong.
#
# What you'll learn:
# - Python runs code from top to bottom, line by line
# - The order of your code matters
# - What happens when Python encounters an error
# - Why indentation (spacing) matters in Python
# - How to read and predict what code will do
# ============================================


# --- THE CODE ---

# Example 1: Top-to-bottom execution
print("--- Example 1: Order matters! ---")
print("I am line 1. I run first.")
print("I am line 2. I run second.")
print("I am line 3. I run third.")
print("See? Top to bottom!")

print()

# Example 2: The order of instructions changes the result
print("--- Example 2: Order changes the result ---")
message = "Hello"
print(message)
message = "Goodbye"
print(message)
# Notice: "message" changed! The second assignment replaced the first.

print()

# Example 3: You must define something BEFORE you use it
print("--- Example 3: Define before you use ---")
greeting = "Welcome to Python!"
print(greeting)
# If you tried to use "greeting" BEFORE defining it on the line
# above, Python would give you an error. It hasn't "seen" it yet!

print()

# Example 4: A step-by-step calculation
print("--- Example 4: Step-by-step calculation ---")
a = 10          # Step 1: Put 10 in box "a"
print("a is:", a)
b = 20          # Step 2: Put 20 in box "b"
print("b is:", b)
c = a + b       # Step 3: Add them, put result in box "c"
print("c is:", c)
d = c * 2       # Step 4: Double it, put result in box "d"
print("d is:", d)
# Python did these in order: 10, 20, 30, 60

print()

# Example 5: What an error looks like (commented out so it won't crash)
print("--- Example 5: What errors look like ---")
print("The next line (if uncommented) would cause an error:")
print('# print("Hello)  <-- missing closing quote')
print('# If you ran that, Python would say:')
print('#   SyntaxError: unterminated string literal')
print('# "Syntax" means grammar. Python is saying:')
print('#   "I don\'t understand this -- the grammar is wrong."')
print("Errors are normal! They help you find and fix mistakes.")

# Here are some common beginner errors:
# print("Hello)         <- Missing closing quote
# print "Hello"         <- Missing parentheses (Python 3 needs them)
# Print("Hello")        <- Capital P -- Python is case-sensitive!
# prnt("Hello")         <- Typo in "print"

print()

# Example 6: Indentation matters (preview)
print("--- Example 6: Indentation preview ---")
print("In Python, spaces at the start of a line MATTER.")
print("This will be very important when we learn if/else and loops.")
print("For now, just remember: don't add random spaces at the start.")
print("Keep your code lined up against the left edge.")

# This would cause an error (commented out):
#     print("I have extra spaces before me!")
# Python would say: IndentationError: unexpected indent
# We will learn WHEN to use indentation in Level 3.


# --- WHAT JUST HAPPENED? ---
#
# EXAMPLE 1: Top-to-bottom
#   Python reads line 1, executes it (prints the text), then moves
#   to line 2, executes it, then line 3, and so on. It is like
#   reading a book: you start at the top of the page and read down.
#
# EXAMPLE 2: Order changes the result
#   message = "Hello"      <- Python stores "Hello" in "message"
#   print(message)         <- Python prints "Hello"
#   message = "Goodbye"    <- Python REPLACES "Hello" with "Goodbye"
#   print(message)         <- Python prints "Goodbye"
#
#   The variable "message" can only hold one value at a time. When
#   you assign a new value, the old one is gone. Think of it like a
#   whiteboard: you can erase what's written and write something new.
#
# EXAMPLE 3: Define before you use
#   Python does not "look ahead." When it reaches a line, it only
#   knows about things it has already seen. If you try to use a
#   variable before creating it, Python says:
#     NameError: name 'greeting' is not defined
#   This is like trying to read a chapter of a book that has not
#   been written yet.
#
# EXAMPLE 4: Step-by-step calculation
#   Each line builds on the previous ones:
#     a = 10       -> a is 10
#     b = 20       -> b is 20
#     c = a + b    -> c is 10 + 20 = 30
#     d = c * 2    -> d is 30 * 2 = 60
#   Python follows the steps in order, just like a recipe:
#     "First, get the flour. Then add water. Then mix."
#   You can't mix before adding water!
#
# EXAMPLE 5: Errors
#   When Python encounters something it does not understand, it
#   STOPS and shows an error message. This is called an "exception"
#   or a "traceback." Key things about errors:
#     - They tell you WHAT went wrong
#     - They tell you WHERE it went wrong (the line number)
#     - They are NOT a sign of failure -- they are a normal part
#       of programming. Even experts get errors!
#
#   Common error types you will see:
#     SyntaxError -- Grammar mistake (missing quote, parenthesis)
#     NameError -- Using a variable that does not exist
#     IndentationError -- Spaces are wrong at the start of a line
#
# EXAMPLE 6: Indentation
#   In many programming languages, indentation (spaces at the start
#   of a line) is just for looks. In Python, it MEANS something.
#   For now, keep everything at the left edge (no extra spaces).
#   We will learn when to indent in later levels (if/else, loops).
#
#   Python cares about indentation because it uses it to group code
#   together. It is like an outline:
#     Main point
#       Sub-point (indented = belongs to main point)
#       Sub-point
#     Another main point


# --- KEY TAKEAWAYS ---
# 1. Python reads code TOP to BOTTOM, one line at a time.
# 2. The ORDER of your code matters. Instructions at the top run
#    before instructions at the bottom.
# 3. You must DEFINE something (like a variable) BEFORE you use it.
# 4. When Python hits an error, it STOPS and tells you what went
#    wrong and where. Errors are normal and helpful!
# 5. Python is CASE-SENSITIVE: "Print" and "print" are different.
# 6. Indentation (spaces at the start of a line) matters in Python.
#    For now, keep code at the left edge.
# 7. Common errors: SyntaxError, NameError, IndentationError.


# --- TRY IT YOURSELF ---
# Challenge 1: Without running the code below, PREDICT what it will
#              print. Write your prediction in a comment, then run
#              it to check.
#
#   x = 5
#   y = 10
#   print(x + y)
#   x = 20
#   print(x + y)
#
# Challenge 2: Rearrange these lines so the code works correctly:
#   (Hint: Define variables before using them!)
#
#   print(result)
#   result = first + second
#   first = 100
#   second = 200
#
# Challenge 3: Intentionally create an error by misspelling "print"
#              as "prnt". Run the file and read the error message.
#              What does Python tell you?
