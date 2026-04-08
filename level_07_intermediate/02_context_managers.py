# ============================================
# Level 7 - Lesson 2: Context Managers
# ============================================
# Real-life analogy: Imagine borrowing a book from the library. You
# check it out, read it, and then you MUST return it. But what if you
# forget? The librarian gets upset, and the book is unavailable for
# others. The "with" statement in Python is like a responsible friend
# who borrows the book for you and ALWAYS returns it -- even if
# something goes wrong while reading. No overdue fees, ever!
#
# What you'll learn:
# - The with open(...) as f: syntax
# - Why "with" is better than manual open/close
# - What happens if you forget to close files
# - Using "with" for reading and writing
# ============================================


# --- THE CODE ---

# THE OLD WAY (what we learned in Lesson 1):
print("=== The Old Way (manual open/close) ===")
file = open("demo_context.txt", "w")
file.write("Hello from the old way!\n")
file.write("I hope someone remembers to close me...\n")
file.close()  # We have to remember this!

file = open("demo_context.txt", "r")
print(file.read())
file.close()  # And this one too!


# THE NEW WAY (with context manager):
print("=== The New Way (with statement) ===")
with open("demo_context.txt", "w") as file:
    file.write("Hello from the new way!\n")
    file.write("I will be closed automatically!\n")
# file is automatically closed here -- no need to call close()!

with open("demo_context.txt", "r") as file:
    print(file.read())
# Again, file is automatically closed.


# ALL READING METHODS WORK INSIDE "with" TOO:
print("=== Reading methods inside 'with' ===")

# First, create a file with some content
with open("demo_context.txt", "w") as f:
    f.write("Apple\n")
    f.write("Banana\n")
    f.write("Cherry\n")
    f.write("Date\n")

# .read() -- entire file as one string
with open("demo_context.txt", "r") as f:
    content = f.read()
    print(f"read(): {repr(content)}")
print()

# .readline() -- one line at a time
with open("demo_context.txt", "r") as f:
    line1 = f.readline()
    line2 = f.readline()
    print(f"readline() #1: {line1}", end="")
    print(f"readline() #2: {line2}", end="")
print()

# .readlines() -- all lines as a list
with open("demo_context.txt", "r") as f:
    lines = f.readlines()
    print(f"readlines(): {lines}")
print()

# Looping line by line
with open("demo_context.txt", "r") as f:
    print("Looping line by line:")
    for line in f:
        print(f"  > {line.strip()}")  # .strip() removes the \n
print()


# WRITING + APPENDING WITH "with":
with open("demo_context.txt", "a") as f:
    f.write("Elderberry\n")
    f.write("Fig\n")

with open("demo_context.txt", "r") as f:
    print("After appending:")
    print(f.read())


# PROVING THE FILE IS CLOSED:
with open("demo_context.txt", "r") as f:
    data = f.read()

print(f"Is the file closed? {f.closed}")  # True!
print()


# WHAT HAPPENS IF YOU FORGET TO CLOSE?
print("=== What happens if you forget to close? ===")
print("Scenario: Opening many files without closing them.")
print()
print("Problem 1: Resource leak -- each open file uses system resources.")
print("  Imagine leaving every water faucet in your house running.")
print("  Eventually, you run out of water pressure (or file handles).")
print()
print("Problem 2: Data loss -- written data may not be saved!")
print("  When you write to a file, Python stores it in a 'buffer'")
print("  (a temporary holding area). The data only gets written to")
print("  the actual file when you close() or flush(). If your program")
print("  crashes before close(), your data could be lost!")
print()
print("Problem 3: File locking -- on Windows, other programs may not")
print("  be able to access a file that Python still has open.")
print()
print("Solution: ALWAYS use 'with'. It closes the file automatically,")
print("  even if an error occurs inside the 'with' block!")


# "with" HANDLES ERRORS GRACEFULLY:
print()
print("=== 'with' handles errors gracefully ===")
try:
    with open("demo_context.txt", "r") as f:
        content = f.read()
        # Even if an error happens here, the file still gets closed!
        result = 10 / 0  # This will cause an error!
except ZeroDivisionError:
    print("An error occurred, but the file was still closed properly.")
    print(f"File closed? {f.closed}")  # True!


# --- WHAT JUST HAPPENED? ---
#
# Let's break it down:
#
# with open("filename.txt", "r") as f:
#   - This is the "context manager" syntax.
#   - It does THREE things:
#     1. Opens the file (just like regular open())
#     2. Gives you a variable "f" to work with the file
#     3. AUTOMATICALLY closes the file when the "with" block ends
#
# How it works behind the scenes:
#   The "with" statement calls special methods on the file object:
#   - __enter__() is called when the block starts (opens the file)
#   - __exit__() is called when the block ends (closes the file)
#   You don't need to know these details yet, just know it handles
#   cleanup for you.
#
# Why is "with" better?
#   1. AUTOMATIC CLEANUP: You can't forget to close the file.
#   2. EXCEPTION SAFE: Even if an error crashes your code inside
#      the "with" block, the file still gets closed properly.
#   3. CLEANER CODE: No need for try/finally blocks to ensure closing.
#   4. READABLE: It is clear where the file is being used.
#
# The variable name "f" is just a convention. You can use any name:
#   with open("file.txt") as my_file:
#   with open("file.txt") as banana:  # Works, but not recommended :)
#
# You can even open MULTIPLE files at once:
#   with open("input.txt") as infile, open("output.txt", "w") as outfile:
#       data = infile.read()
#       outfile.write(data.upper())
#
# RULE OF THUMB:
#   From now on, ALWAYS use "with" when working with files.
#   The old open/close way is shown only so you understand what
#   "with" is doing for you automatically.


# --- KEY TAKEAWAYS ---
# 1. with open("file.txt") as f: is the BEST way to work with files.
# 2. The file is automatically closed when the "with" block ends.
# 3. Even if an error occurs, "with" ensures the file is closed.
# 4. Forgetting to close files can cause resource leaks and data loss.
# 5. You can use any variable name after "as" (f, file, data, etc.).
# 6. All reading/writing methods work the same inside a "with" block.
# 7. From now on, ALWAYS use "with" for file operations.


# --- TRY IT YOURSELF ---
# Challenge 1: Use "with" to create a file called "diary.txt" and
#              write 3 lines about your day. Then use another "with"
#              block to read and print the contents.
#
# Challenge 2: Open "diary.txt" in append mode (using "with") and add
#              one more line. Read and print the updated file.
#
# Challenge 3: Try opening a file that does not exist in "r" mode.
#              What error do you get? (We'll learn to handle this in
#              Lesson 4!)
