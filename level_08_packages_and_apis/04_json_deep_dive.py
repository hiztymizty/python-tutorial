# ============================================
# Level 8 - Lesson 4: JSON Deep Dive
# ============================================
# Real-life analogy: Imagine you and a friend speak different
# languages. To communicate, you both agree on one shared format
# -- maybe a simple form with labeled boxes. You fill out the
# form (serialize), send it over, and your friend reads it
# (deserialize). JSON is that universal form. It's a text format
# that virtually every programming language can read and write.
#
# JSON looks almost exactly like Python dictionaries and lists.
# That's not a coincidence -- it was designed to be human-readable.
# But there are some tricky differences you need to know.
#
# What you'll learn:
# - What JSON actually is
# - json.dumps() -- Python object --> JSON string
# - json.loads() -- JSON string --> Python object
# - json.dump() / json.load() -- file operations
# - Pretty printing with indent
# - Common gotchas and pitfalls
# ============================================


# --- THE CODE ---

import json


# ---- Step 1: What IS JSON? ----
print("=" * 55)
print("1. What is JSON?")
print("=" * 55)
print("""
JSON = JavaScript Object Notation

It's just TEXT that follows a specific format.
It looks like Python dictionaries and lists, but it's a STRING.

Here's what JSON looks like:
{
    "name": "Alice",
    "age": 30,
    "is_student": false,
    "courses": ["Math", "Science"],
    "address": null
}

Key differences from Python:
  Python       JSON
  ------       ----
  True         true        (lowercase!)
  False        false       (lowercase!)
  None         null        (different word!)
  'single'     "double"    (JSON ONLY uses double quotes)
  (1, 2, 3)    [1, 2, 3]  (no tuples in JSON -- becomes a list)
""")


# ---- Step 2: json.dumps() -- Python to JSON string ----
# "dumps" = dump to STRING
# Think: "dump-s" where 's' stands for 'string'

print("=" * 55)
print("2. json.dumps() -- Python dict --> JSON string")
print("=" * 55)

# Start with a regular Python dictionary:
person = {
    "name": "Alice",
    "age": 30,
    "is_student": True,        # Python True (capital T)
    "grades": [95, 87, 92],
    "address": None,           # Python None
}

# Convert to a JSON string:
json_string = json.dumps(person)

print(f"Python dict type:  {type(person)}")
print(f"JSON string type:  {type(json_string)}")
print()
print(f"Python dict: {person}")
print(f"JSON string: {json_string}")
print()

# Line-by-line:
# json.dumps(person)
#   Takes a Python object (dict, list, str, int, float, bool, None)
#   Returns a STRING in JSON format.
#   Notice: True became true, None became null.


# ---- Step 3: Pretty Printing with indent ----
# That one-line JSON blob is hard to read. Let's make it pretty!

print("=" * 55)
print("3. Pretty Printing with indent")
print("=" * 55)

pretty_json = json.dumps(person, indent=4)
print(pretty_json)
print()

# indent=4 adds 4 spaces of indentation at each level.
# indent=2 is also popular. Pick whatever you find readable.

# You can also sort the keys alphabetically:
sorted_json = json.dumps(person, indent=4, sort_keys=True)
print("--- Sorted keys ---")
print(sorted_json)
print()


# ---- Step 4: json.loads() -- JSON string to Python ----
# "loads" = load from STRING
# This is the REVERSE of dumps.

print("=" * 55)
print("4. json.loads() -- JSON string --> Python dict")
print("=" * 55)

# Here's a JSON string (maybe you received this from an API):
json_text = '{"name": "Bob", "age": 25, "is_student": true, "gpa": null}'

# Parse it into a Python dictionary:
parsed = json.loads(json_text)

print(f"JSON string type: {type(json_text)}")
print(f"Parsed type:      {type(parsed)}")
print()
print(f"Name:       {parsed['name']}")
print(f"Age:        {parsed['age']}")
print(f"Is student: {parsed['is_student']}  (type: {type(parsed['is_student']).__name__})")
print(f"GPA:        {parsed['gpa']}  (type: {type(parsed['gpa']).__name__})")
print()

# Line-by-line:
# json.loads(json_text)
#   Takes a JSON-formatted STRING
#   Returns a Python object (dict, list, etc.)
#   Notice: true became True, null became None


# ---- Step 5: json.dump() and json.load() -- File Operations ----
# dump (no 's')  = write Python object to a FILE
# load (no 's')  = read from a FILE into a Python object
#
# Notice the pattern:
#   dumps / loads = work with STRINGS
#   dump / load   = work with FILES

print("=" * 55)
print("5. json.dump() and json.load() -- File I/O")
print("=" * 55)

# Data to save:
students = [
    {"name": "Alice", "grade": 95, "passed": True},
    {"name": "Bob", "grade": 67, "passed": False},
    {"name": "Charlie", "grade": 82, "passed": True},
]

# Write to a file:
filename = "students.json"
with open(filename, "w") as f:
    json.dump(students, f, indent=4)
print(f"Saved data to {filename}")

# Read it back:
with open(filename, "r") as f:
    loaded_students = json.load(f)

print(f"Loaded {len(loaded_students)} students from file:")
for student in loaded_students:
    status = "PASS" if student["passed"] else "FAIL"
    print(f"  {student['name']}: {student['grade']} ({status})")
print()

# Line-by-line:
# json.dump(students, f, indent=4)
#   Write the `students` list to file `f` with pretty formatting.
#   Note: first arg = data, second arg = file object
#
# json.load(f)
#   Read the file and parse it into a Python object.
#   Returns whatever was stored -- a dict, list, etc.

# Clean up the demo file:
import os
os.remove(filename)
print(f"(Cleaned up {filename})")
print()


# ---- Step 6: JSON with Nested Data ----
print("=" * 55)
print("6. Working with Nested JSON")
print("=" * 55)

# Real-world JSON is often deeply nested:
api_response = {
    "status": "success",
    "data": {
        "user": {
            "id": 42,
            "name": "Alice",
            "contacts": {
                "email": "alice@example.com",
                "phone": "+1-555-0123",
            },
            "orders": [
                {"id": 1001, "item": "Laptop", "price": 999.99},
                {"id": 1002, "item": "Mouse", "price": 29.99},
            ],
        }
    },
    "timestamp": "2026-04-02T12:00:00Z",
}

# Navigate the nested structure step by step:
user = api_response["data"]["user"]
email = user["contacts"]["email"]
first_order = user["orders"][0]

print("Navigating nested JSON:")
print(f"  User name:    {user['name']}")
print(f"  Email:        {email}")
print(f"  First order:  {first_order['item']} (${first_order['price']})")
print(f"  Total orders: {len(user['orders'])}")
print()

# Pretty-print the whole thing:
print("Full structure (pretty-printed):")
print(json.dumps(api_response, indent=2))
print()


# ---- Step 7: Common Gotchas ----
print("=" * 55)
print("7. Common Gotchas and Pitfalls")
print("=" * 55)

# GOTCHA 1: JSON keys MUST be strings
print("--- Gotcha 1: Keys must be strings ---")
python_dict = {1: "one", 2: "two", (3, 4): "tuple_key"}

# Integer keys get converted to strings automatically:
json_str = json.dumps({1: "one", 2: "two"})
print(f"  Integer keys: {json_str}")  # {"1": "one", "2": "two"}
print(f"  Notice: 1 became '1' (string)")
print()

# But tuple keys will CRASH:
try:
    json.dumps({(3, 4): "oops"})
except TypeError as e:
    print(f"  Tuple key error: {e}")
print()

# GOTCHA 2: Not everything is JSON-serializable
print("--- Gotcha 2: Not everything can be converted ---")
import datetime

data_with_date = {"event": "Party", "when": datetime.datetime.now()}

try:
    json.dumps(data_with_date)
except TypeError as e:
    print(f"  Date error: {e}")

# Fix: convert the date to a string first
data_with_date["when"] = data_with_date["when"].isoformat()
print(f"  Fixed: {json.dumps(data_with_date)}")
print()

# GOTCHA 3: Single quotes are NOT valid JSON
print("--- Gotcha 3: Single quotes are not valid JSON ---")
bad_json = "{'name': 'Alice'}"   # Python uses single quotes, JSON doesn't!
try:
    json.loads(bad_json)
except json.JSONDecodeError as e:
    print(f"  Single quote error: {e}")

good_json = '{"name": "Alice"}'   # Double quotes only!
print(f"  Fixed: {json.loads(good_json)}")
print()

# GOTCHA 4: Sets and tuples
print("--- Gotcha 4: Sets and tuples ---")

# Tuples become lists:
data = {"coords": (10, 20)}
result = json.dumps(data)
print(f"  Tuple (10, 20) becomes: {result}")  # [10, 20]

# Sets can't be serialized at all:
try:
    json.dumps({"tags": {"python", "coding"}})
except TypeError as e:
    print(f"  Set error: {e}")
    # Fix: convert to list first
    fixed = json.dumps({"tags": list({"python", "coding"})})
    print(f"  Fixed with list(): {fixed}")
print()


# ---- Step 8: Useful Patterns ----
print("=" * 55)
print("8. Useful Patterns")
print("=" * 55)

# Pattern 1: Safe JSON parsing
print("--- Safe parsing with defaults ---")
json_text = '{"name": "Alice"}'
data = json.loads(json_text)

# Use .get() to avoid KeyError on missing keys:
name = data.get("name", "Unknown")
age = data.get("age", "Not provided")
print(f"  Name: {name}")
print(f"  Age:  {age}")
print()

# Pattern 2: Copying a dict with JSON (deep copy trick)
print("--- Deep copy with JSON ---")
original = {"a": [1, 2, 3], "b": {"nested": True}}
copy = json.loads(json.dumps(original))
copy["a"].append(4)
print(f"  Original: {original['a']}")  # [1, 2, 3] -- not modified!
print(f"  Copy:     {copy['a']}")      # [1, 2, 3, 4]
print()

# Pattern 3: Reading a JSON config file
print("--- JSON as a config file ---")
config_json = """{
    "app_name": "MyApp",
    "debug": true,
    "max_retries": 3,
    "database": {
        "host": "localhost",
        "port": 5432
    }
}"""

config = json.loads(config_json)
print(f"  App:     {config['app_name']}")
print(f"  Debug:   {config['debug']}")
print(f"  DB host: {config['database']['host']}")
print()


# --- WHAT JUST HAPPENED? ---
# 1. JSON is a universal text format for exchanging data.
# 2. It looks like Python dicts/lists, but there are differences:
#    - true/false (lowercase), null (not None), double quotes only.
# 3. json.dumps(obj)       --> Python to JSON STRING
# 4. json.loads(string)    --> JSON STRING to Python
# 5. json.dump(obj, file)  --> Python to JSON FILE
# 6. json.load(file)       --> JSON FILE to Python
# 7. Use indent=4 to make JSON human-readable.
# 8. Not everything can be converted to JSON (dates, sets, tuples
#    change shape, and custom objects need special handling).
#
# Memory trick for the function names:
#   "s" at the end = String   (dumps/loads work with strings)
#   no "s"         = File     (dump/load work with files)


# --- KEY TAKEAWAYS ---
# 1. json.dumps() converts Python --> JSON string
# 2. json.loads() converts JSON string --> Python
# 3. json.dump()  writes Python data to a JSON file
# 4. json.load()  reads a JSON file into Python
# 5. Use indent= for pretty printing
# 6. JSON only supports: strings, numbers, booleans, null, arrays, objects
# 7. Always use double quotes in JSON strings
# 8. Use .get() for safe access to parsed JSON data


# --- TRY IT YOURSELF ---
# 1. Create a dictionary representing yourself (name, age, hobbies list).
#    Convert it to a pretty-printed JSON string and print it.
# 2. Save that dictionary to a file called "me.json", then load it back.
# 3. Parse this JSON string and print each person's name:
#    '[{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]'
# 4. Try to convert a dict with a set value -- fix the error.
# 5. Create a nested JSON structure (like the API response example)
#    and practice navigating to specific values.
