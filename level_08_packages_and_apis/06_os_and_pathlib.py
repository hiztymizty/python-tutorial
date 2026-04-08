# ============================================
# Level 8 - Lesson 6: os and pathlib Modules
# ============================================
# Real-life analogy: Think of your computer's file system as a
# BUILDING. Folders are ROOMS, files are OBJECTS in those rooms,
# and file paths are the DIRECTIONS to get to a specific room.
#
# The `os` module is like an old-school building directory -- it
# works, but it's a bit clunky. The `pathlib` module is like a
# modern interactive map -- it's cleaner, more intuitive, and
# the recommended way to handle paths in modern Python.
#
# What you'll learn:
# - os module: navigate, list, create, rename, and delete
# - os.path: join paths, check existence
# - pathlib.Path: the modern approach
# - pathlib's / operator, .glob(), and more
# ============================================


# --- THE CODE ---

import os
from pathlib import Path


# ---- Step 1: os Module Basics -- Where Am I? ----
print("=" * 55)
print("1. os Module Basics")
print("=" * 55)

# Get the current working directory (which "room" are you in?)
cwd = os.getcwd()
print(f"Current directory: {cwd}")
print()

# List everything in the current directory (look around the room)
print("Files and folders here:")
for item in os.listdir(cwd):
    print(f"  {item}")
print()

# Line-by-line:
# os.getcwd()    -- "Get Current Working Directory" -- where am I?
# os.listdir()   -- List all items in a directory (files + folders)


# ---- Step 2: os Module -- Creating and Managing Directories ----
print("=" * 55)
print("2. Creating and Managing Directories with os")
print("=" * 55)

# Create a directory (build a new room)
demo_dir = os.path.join(cwd, "os_demo_folder")

if not os.path.exists(demo_dir):
    os.mkdir(demo_dir)
    print(f"Created: {demo_dir}")
else:
    print(f"Already exists: {demo_dir}")

# Create nested directories (build a hallway of rooms)
nested_dir = os.path.join(demo_dir, "level1", "level2", "level3")

if not os.path.exists(nested_dir):
    os.makedirs(nested_dir)   # makedirs creates ALL missing parents
    print(f"Created nested: {nested_dir}")
print()

# Line-by-line:
# os.mkdir(path)      -- Create ONE directory (parent must exist)
# os.makedirs(path)   -- Create directory AND all missing parents
# os.path.exists()    -- Check if a path exists (file or folder)


# ---- Step 3: os.path -- Working with Paths ----
print("=" * 55)
print("3. os.path -- Working with Paths")
print("=" * 55)

# NEVER build paths by gluing strings with + or f-strings!
# Different operating systems use different separators:
#   Windows: C:\Users\name\file.txt
#   Mac/Linux: /home/name/file.txt
# os.path.join() handles this for you.

# Join paths safely:
file_path = os.path.join(demo_dir, "hello.txt")
print(f"Joined path: {file_path}")

# Create a file to work with:
with open(file_path, "w") as f:
    f.write("Hello from os module!")

# Check what kind of thing a path points to:
print(f"Exists?    {os.path.exists(file_path)}")
print(f"Is file?   {os.path.isfile(file_path)}")
print(f"Is dir?    {os.path.isdir(file_path)}")
print(f"Is dir?    {os.path.isdir(demo_dir)}")    # True!
print()

# Split a path into parts:
print("--- Splitting paths ---")
print(f"Full path:  {file_path}")
print(f"Directory:  {os.path.dirname(file_path)}")   # The folder
print(f"Filename:   {os.path.basename(file_path)}")   # The file
print(f"Split:      {os.path.split(file_path)}")       # (dir, file) tuple
print(f"Extension:  {os.path.splitext(file_path)}")    # (name, .ext) tuple
print()

# Get file info:
size = os.path.getsize(file_path)
print(f"File size: {size} bytes")
print()


# ---- Step 4: os Module -- Rename and Remove ----
print("=" * 55)
print("4. os -- Rename and Remove")
print("=" * 55)

# Rename a file (move it)
new_path = os.path.join(demo_dir, "greeting.txt")
os.rename(file_path, new_path)
print(f"Renamed: {os.path.basename(file_path)} --> {os.path.basename(new_path)}")

# Check it worked:
print(f"Old exists? {os.path.exists(file_path)}")    # False
print(f"New exists? {os.path.exists(new_path)}")      # True

# Remove the file:
os.remove(new_path)
print(f"Removed: {os.path.basename(new_path)}")
print(f"Still exists? {os.path.exists(new_path)}")    # False
print()

# Line-by-line:
# os.rename(old, new)  -- Rename or move a file
# os.remove(path)      -- Delete a file (NOT a directory!)
# os.rmdir(path)       -- Delete an EMPTY directory
# For non-empty dirs:  use shutil.rmtree(path) (be VERY careful!)


# ---- Step 5: os.walk() -- Explore an Entire Directory Tree ----
print("=" * 55)
print("5. os.walk() -- Explore a Directory Tree")
print("=" * 55)

# os.walk() visits every folder in a directory tree.
# It's like walking through every room in the building.

# Create some demo files first:
for folder_name in ["docs", "images"]:
    folder = os.path.join(demo_dir, folder_name)
    os.makedirs(folder, exist_ok=True)
    for i in range(2):
        filepath = os.path.join(folder, f"file_{i}.txt")
        with open(filepath, "w") as f:
            f.write(f"Demo file {i}")

# Now walk through everything:
print(f"Walking through: {demo_dir}")
for dirpath, dirnames, filenames in os.walk(demo_dir):
    level = dirpath.replace(demo_dir, "").count(os.sep)
    indent = "  " * level
    print(f"{indent}{os.path.basename(dirpath)}/")
    sub_indent = "  " * (level + 1)
    for filename in filenames:
        print(f"{sub_indent}{filename}")
print()

# Line-by-line:
# os.walk(path) yields (dirpath, dirnames, filenames) for each folder.
# dirpath   = full path of the current folder
# dirnames  = list of subfolder names
# filenames = list of file names in this folder


# ============================================================
# ENTER pathlib -- THE MODERN WAY
# ============================================================

print("=" * 55)
print("6. pathlib.Path -- The Modern Approach")
print("=" * 55)
print("""
pathlib was added in Python 3.4 and is now the RECOMMENDED way
to work with file paths. It's object-oriented, meaning paths
are objects with methods, not just strings.

The biggest difference: pathlib uses the / OPERATOR to join paths!
""")

# ---- Step 6: pathlib Basics ----

# Get the current directory:
current = Path.cwd()
print(f"Current dir: {current}")

# Your home directory:
home = Path.home()
print(f"Home dir:    {home}")

# Create a path:
demo_path = Path(demo_dir)
print(f"Demo path:   {demo_path}")
print(f"Type:        {type(demo_path)}")
print()


# ---- Step 7: The / Operator -- Path Joining Made Beautiful ----
print("=" * 55)
print("7. The / Operator")
print("=" * 55)

# OLD WAY (os.path.join):
old_way = os.path.join("folder", "subfolder", "file.txt")

# NEW WAY (pathlib /):
new_way = Path("folder") / "subfolder" / "file.txt"

print(f"os.path.join: {old_way}")
print(f"pathlib /:    {new_way}")
print()

# The / operator makes path building SO much cleaner:
project = Path.cwd() / "my_project"
config = project / "config" / "settings.json"
readme = project / "README.md"

print(f"Project: {project}")
print(f"Config:  {config}")
print(f"README:  {readme}")
print()


# ---- Step 8: pathlib Path Properties ----
print("=" * 55)
print("8. Path Properties")
print("=" * 55)

# Let's examine a path's parts:
example = Path("/home/user/documents/report.pdf")

print(f"Full path:   {example}")
print(f".name:       {example.name}")        # "report.pdf"
print(f".stem:       {example.stem}")        # "report" (no extension)
print(f".suffix:     {example.suffix}")      # ".pdf"
print(f".parent:     {example.parent}")      # "/home/user/documents"
print(f".parents:    {list(example.parents)}")
print(f".parts:      {example.parts}")       # ('/', 'home', 'user', ...)
print()

# Compare with os.path (so much more readable!):
# os.path.basename(path)  -->  path.name
# os.path.dirname(path)   -->  path.parent
# os.path.splitext(path)  -->  path.stem + path.suffix


# ---- Step 9: pathlib -- Checking Existence and Type ----
print("=" * 55)
print("9. Existence and Type Checks")
print("=" * 55)

demo_pathlib = Path(demo_dir)

print(f"Path: {demo_pathlib}")
print(f".exists():  {demo_pathlib.exists()}")
print(f".is_dir():  {demo_pathlib.is_dir()}")
print(f".is_file(): {demo_pathlib.is_file()}")

# Check a file:
test_file = demo_pathlib / "docs" / "file_0.txt"
print(f"\nPath: {test_file}")
print(f".exists():  {test_file.exists()}")
print(f".is_file(): {test_file.is_file()}")
print()


# ---- Step 10: pathlib -- .glob() and .rglob() ----
# These are INCREDIBLY useful for finding files!

print("=" * 55)
print("10. .glob() and .rglob() -- Finding Files")
print("=" * 55)

# .glob() -- Find files matching a pattern in THIS directory
print("--- .glob('*.txt') -- text files in docs/ ---")
docs_dir = demo_pathlib / "docs"
for txt_file in docs_dir.glob("*.txt"):
    print(f"  {txt_file.name}")

# .rglob() -- Find files RECURSIVELY (in all subdirectories)
print("\n--- .rglob('*.txt') -- ALL text files everywhere ---")
for txt_file in demo_pathlib.rglob("*.txt"):
    # Show the path relative to demo_dir:
    print(f"  {txt_file.relative_to(demo_pathlib)}")

# More glob patterns:
# *.py           -- all Python files
# **/*.py        -- all Python files (recursive, same as rglob)
# data_*.csv     -- files starting with "data_" ending with ".csv"
# ?????.txt      -- files with exactly 5-character names
print()


# ---- Step 11: pathlib -- Creating, Reading, Writing ----
print("=" * 55)
print("11. pathlib -- File Operations")
print("=" * 55)

# Create directories:
new_dir = demo_pathlib / "pathlib_test"
new_dir.mkdir(exist_ok=True)    # exist_ok=True won't error if it exists
print(f"Created: {new_dir}")

# Write to a file (one-liner!):
test_file = new_dir / "message.txt"
test_file.write_text("Hello from pathlib!")
print(f"Wrote to: {test_file.name}")

# Read from a file (one-liner!):
content = test_file.read_text()
print(f"Read: '{content}'")

# Write bytes (for binary files like images):
# test_file.write_bytes(b"raw bytes here")
# test_file.read_bytes()

# Get file stats:
stats = test_file.stat()
print(f"Size: {stats.st_size} bytes")
print()

# Compare with the old way:
# OLD: with open(path, "w") as f: f.write("text")  # 2 lines
# NEW: Path(path).write_text("text")                # 1 line!


# ---- Step 12: pathlib -- Renaming and Deleting ----
print("=" * 55)
print("12. pathlib -- Rename and Delete")
print("=" * 55)

# Rename:
old_file = new_dir / "message.txt"
renamed = old_file.rename(new_dir / "renamed_message.txt")
print(f"Renamed to: {renamed.name}")

# Delete a file:
renamed.unlink()
print(f"Deleted: {renamed.name}")
print(f"Still exists? {renamed.exists()}")

# Delete an empty directory:
new_dir.rmdir()
print(f"Removed dir: {new_dir.name}")
print()


# ---- Cleanup: Remove demo directory ----
import shutil
shutil.rmtree(demo_dir)
print(f"Cleaned up demo folder: {demo_dir}")
print()


# ---- Step 13: os vs pathlib Cheat Sheet ----
print("=" * 55)
print("13. os vs pathlib Cheat Sheet")
print("=" * 55)
print("""
Task                    os way                      pathlib way
----                    ------                      -----------
Current directory       os.getcwd()                 Path.cwd()
Home directory          os.path.expanduser("~")     Path.home()
Join paths              os.path.join(a, b)          Path(a) / b
Check exists            os.path.exists(p)           Path(p).exists()
Is file?                os.path.isfile(p)           Path(p).is_file()
Is directory?           os.path.isdir(p)            Path(p).is_dir()
File name               os.path.basename(p)         Path(p).name
Directory name          os.path.dirname(p)          Path(p).parent
Extension               os.path.splitext(p)[1]      Path(p).suffix
Create directory        os.mkdir(p)                 Path(p).mkdir()
Create nested dirs      os.makedirs(p)              Path(p).mkdir(parents=True)
List directory          os.listdir(p)               list(Path(p).iterdir())
Find files              (manual loop)               Path(p).glob("*.txt")
Read file               open(p).read()              Path(p).read_text()
Write file              open(p, "w").write(s)       Path(p).write_text(s)
Delete file             os.remove(p)                Path(p).unlink()
Delete empty dir        os.rmdir(p)                 Path(p).rmdir()
Rename                  os.rename(old, new)         Path(old).rename(new)

RECOMMENDATION: Use pathlib for new code. It's cleaner and more Pythonic.
You'll still see os.path in older code, so know both.
""")


# --- WHAT JUST HAPPENED? ---
# 1. The `os` module gives you functions to interact with the
#    operating system: navigate directories, manage files, etc.
# 2. `os.path` has utilities for working with file path strings.
# 3. `pathlib.Path` is the MODERN replacement -- it treats paths
#    as objects with methods and properties.
# 4. pathlib's / operator makes path joining beautiful.
# 5. .glob() and .rglob() make finding files effortless.
# 6. pathlib has one-liners for reading/writing files.
#
# Building analogy recap:
#   Directory = Room in a building
#   File = Object in a room
#   Path = Directions to reach a room
#   os.getcwd() = "Which room am I in?"
#   os.listdir() = "What's in this room?"
#   os.mkdir() = "Build a new room"
#   Path.glob() = "Find all rooms with a certain name"


# --- KEY TAKEAWAYS ---
# 1. Use os for system interaction (environment, processes)
# 2. Use pathlib for file paths (it's the modern way)
# 3. NEVER build paths with string concatenation -- use / or join()
# 4. Always check .exists() before operating on files
# 5. Use .glob() and .rglob() to find files by pattern
# 6. pathlib has convenient .read_text() and .write_text() methods
# 7. Use shutil.rmtree() carefully for deleting non-empty directories


# --- TRY IT YOURSELF ---
# 1. Print the current directory and list all .py files in it.
# 2. Create a folder called "my_project" with subfolders "src" and "tests".
# 3. Use pathlib to create a file in each subfolder, then list them with .rglob().
# 4. Use os.walk() to print a tree view of any folder on your computer.
# 5. Write a script that finds all .txt files in a folder and prints their sizes.
