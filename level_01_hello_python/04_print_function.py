# ============================================
# Level 1 - Lesson 4: The print() Function
# ============================================
# Real-life analogy: print() is like a megaphone. Whatever you hand
# it, it shouts out to the screen for everyone to see. You can hand
# it words, numbers, or a mix of both. You can even tell it HOW to
# shout -- with spaces, commas, or all on one line. It is the most
# basic and most important tool in your Python toolbox.
#
# What you'll learn:
# - Printing text (strings)
# - Printing numbers
# - Printing multiple things at once
# - The "sep" parameter (what goes BETWEEN items)
# - The "end" parameter (what goes at the END of the line)
# - Printing blank lines
# - A sneak peek at f-strings (fancy text formatting)
# ============================================


# --- THE CODE ---

# 1. Printing text (strings)
print("Hello, World!")
print('You can also use single quotes.')

# 2. Printing numbers
print(42)
print(3.14)
print(100 + 200)

# 3. Printing multiple things at once
print("My name is", "Alice")
print("I am", 25, "years old")
print("I have", 3, "cats and", 2, "dogs")

# 4. The "sep" parameter -- what goes BETWEEN items
print("2025", "01", "15", sep="-")
print("apple", "banana", "cherry", sep=", ")
print("one", "two", "three", sep=" -> ")
print("H", "E", "L", "L", "O", sep="")

# 5. The "end" parameter -- what goes at the END
print("Loading", end="")
print(".", end="")
print(".", end="")
print(".")
print()
print("Line 1", end=" | ")
print("Line 2", end=" | ")
print("Line 3")

# 6. Using sep AND end together
print("A", "B", "C", sep="-", end="!\n")

# 7. Blank lines
print("Before the gap")
print()
print()
print("After the gap (two blank lines above)")

# 8. Printing special characters
print("She said, \"Hello!\"")
print('She said, "Hello!"')
print("Line one\nLine two\nLine three")
print("Column1\tColumn2\tColumn3")

# 9. Sneak peek: f-strings (formatted strings)
name = "Alice"
age = 25
print(f"My name is {name} and I am {age} years old.")
print(f"In 10 years, I will be {age + 10} years old.")


# --- WHAT JUST HAPPENED? ---
#
# Let's break down each section:
#
# SECTION 1: Printing text
#   print("Hello, World!")
#   - Text inside quotes is called a "string."
#   - You can use double quotes "..." or single quotes '...'
#   - Both work exactly the same way. Pick whichever you prefer.
#
# SECTION 2: Printing numbers
#   print(42)
#   - Numbers do NOT need quotes. Python knows 42 is a number.
#   print(100 + 200)
#   - Python calculates 100 + 200 = 300 first, then prints 300.
#   - Python does the math before printing. Smart, right?
#
# SECTION 3: Printing multiple things
#   print("My name is", "Alice")
#   - You can give print() multiple items separated by commas.
#   - Python automatically puts a SPACE between each item.
#   - This works with text, numbers, or a mix of both.
#
# SECTION 4: The "sep" parameter
#   print("2025", "01", "15", sep="-")
#   -> Output: 2025-01-15
#   - "sep" stands for "separator."
#   - By default, sep is a space " ".
#   - You can change it to anything: a dash, a comma, an arrow, etc.
#   - sep="" means NO separator (items are glued together).
#   - Think of sep as the "glue" between items.
#
# SECTION 5: The "end" parameter
#   print("Loading", end="")
#   - By default, print() adds a "new line" at the end. That is why
#     each print() normally starts on a new line.
#   - end="" means "don't go to a new line after printing."
#   - So the next print() continues on the SAME line.
#   - We used this to print "Loading..." all on one line.
#
#   print("Line 1", end=" | ")
#   - This ends the line with " | " instead of a new line.
#
# SECTION 6: Using sep AND end together
#   print("A", "B", "C", sep="-", end="!\n")
#   -> Output: A-B-C!
#   - sep="-" puts dashes between A, B, and C
#   - end="!\n" puts an exclamation mark at the end, then a new line
#   - \n means "new line" -- it is a special character
#
# SECTION 7: Blank lines
#   print()
#   - An empty print() just prints a blank line.
#   - Use this to add visual spacing in your output.
#
# SECTION 8: Special characters
#   \" inside a string means: "This is a quote CHARACTER, not the
#      end of the string."
#   \n means: "Start a new line here."
#   \t means: "Add a tab (big space) here."
#   These are called "escape characters" because the backslash \
#   "escapes" the normal meaning of the next character.
#
#   Alternatively, you can use single quotes on the outside to
#   include double quotes inside: 'She said, "Hello!"'
#
# SECTION 9: f-strings (formatted strings)
#   name = "Alice"
#   - This creates a VARIABLE called "name" and stores "Alice" in it.
#   - Think of a variable as a labeled box. The label is "name" and
#     inside the box is "Alice."
#   - We will learn much more about variables in Level 2!
#
#   print(f"My name is {name} and I am {age} years old.")
#   - The "f" before the quote makes this an "f-string."
#   - f-strings let you put variables inside curly braces { }.
#   - Python replaces {name} with "Alice" and {age} with 25.
#   - You can even do math inside the braces: {age + 10} = 35.
#   - f-strings are SUPER useful. We will use them a LOT.


# --- KEY TAKEAWAYS ---
# 1. print() displays whatever you put inside it on the screen.
# 2. Strings (text) go in quotes. Numbers do not need quotes.
# 3. Commas in print() separate multiple items. Python adds spaces
#    between them by default.
# 4. sep="..." controls what goes BETWEEN items (default is a space).
# 5. end="..." controls what goes at the END of the line (default
#    is a new line).
# 6. print() with nothing inside prints a blank line.
# 7. Special characters: \" for quotes, \n for new line, \t for tab.
# 8. f-strings let you embed variables and math directly in text:
#    f"Hello, {name}!"


# --- TRY IT YOURSELF ---
# Challenge 1: Use print() to display your full name, your age,
#              and your favorite color -- all in one print() call.
#
# Challenge 2: Use the sep parameter to print today's date in this
#              format: 04/02/2026 (use "/" as the separator).
#
# Challenge 3: Use end="" to print the letters of your first name
#              one at a time, all on the same line.
#
# Challenge 4: Create two variables (like name and age in section 9)
#              and use an f-string to print a sentence about yourself.
