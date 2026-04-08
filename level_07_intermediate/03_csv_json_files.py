# ============================================
# Level 7 - Lesson 3: CSV and JSON Files
# ============================================
# Real-life analogy: Think of CSV files as a spreadsheet -- rows and
# columns of data, like an Excel file but simpler. Think of JSON files
# as a structured notebook -- like a contacts list where each person
# has a name, phone number, and email neatly organized. Both are
# incredibly common ways to store and share data.
#
# What you'll learn:
# - Reading and writing CSV files with the csv module
# - Reading and writing JSON files with the json module
# - json.dumps(), json.loads(), json.dump(), json.load()
# - Practical examples: saving/loading settings and data
# ============================================


# --- THE CODE ---

import csv
import json


# =====================
# PART 1: CSV FILES
# =====================
print("=" * 50)
print("PART 1: CSV FILES")
print("=" * 50)
print()

# CSV = Comma-Separated Values
# It's just a text file where each line is a row, and values are
# separated by commas. Like a simple spreadsheet.

# STEP 1: Writing a CSV file
print("--- Writing a CSV file ---")
students = [
    ["Name", "Age", "Grade"],       # Header row
    ["Alice", 20, "A"],
    ["Bob", 22, "B+"],
    ["Charlie", 21, "A-"],
    ["Diana", 23, "B"],
]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    for row in students:
        writer.writerow(row)

print("students.csv created!")
print()

# STEP 2: Reading a CSV file
print("--- Reading a CSV file ---")
with open("students.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)  # Each row is a list of strings
print()

# STEP 3: Reading CSV into a list (skipping header)
print("--- Reading CSV (skipping header) ---")
with open("students.csv", "r") as f:
    reader = csv.reader(f)
    header = next(reader)  # Read and skip the header row
    print(f"Columns: {header}")
    for row in reader:
        name, age, grade = row
        print(f"  {name} is {age} years old with grade {grade}")
print()

# STEP 4: Using DictReader (rows as dictionaries!)
print("--- Using DictReader (rows become dictionaries) ---")
with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"  {row['Name']}: Age={row['Age']}, Grade={row['Grade']}")
print()

# STEP 5: Using DictWriter
print("--- Using DictWriter ---")
employees = [
    {"name": "Eve", "role": "Developer", "salary": 75000},
    {"name": "Frank", "role": "Designer", "salary": 68000},
    {"name": "Grace", "role": "Manager", "salary": 85000},
]

with open("employees.csv", "w", newline="") as f:
    fieldnames = ["name", "role", "salary"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()  # Writes the header row
    for employee in employees:
        writer.writerow(employee)

print("employees.csv created!")
print()


# =====================
# PART 2: JSON FILES
# =====================
print("=" * 50)
print("PART 2: JSON FILES")
print("=" * 50)
print()

# JSON = JavaScript Object Notation
# It looks almost exactly like Python dictionaries and lists!
# It's the most popular format for web APIs and config files.

# STEP 1: Python data -> JSON string (json.dumps)
print("--- json.dumps() -- Python to JSON string ---")
settings = {
    "username": "alice",
    "theme": "dark",
    "font_size": 14,
    "notifications": True,
    "languages": ["Python", "JavaScript", "Rust"],
}

json_string = json.dumps(settings)
print(f"JSON string: {json_string}")
print(f"Type: {type(json_string)}")  # It's a regular string!
print()

# Pretty-printed JSON (easier to read)
print("--- Pretty-printed JSON ---")
pretty_json = json.dumps(settings, indent=4)
print(pretty_json)
print()

# STEP 2: JSON string -> Python data (json.loads)
print("--- json.loads() -- JSON string to Python ---")
json_text = '{"name": "Bob", "age": 25, "hobbies": ["reading", "gaming"]}'
data = json.loads(json_text)
print(f"Python dict: {data}")
print(f"Name: {data['name']}")
print(f"First hobby: {data['hobbies'][0]}")
print(f"Type: {type(data)}")  # It's a dictionary!
print()

# STEP 3: Writing JSON to a file (json.dump)
print("--- json.dump() -- Write Python data to a JSON file ---")
app_config = {
    "app_name": "My Cool App",
    "version": "2.1.0",
    "debug_mode": False,
    "max_users": 100,
    "database": {
        "host": "localhost",
        "port": 5432,
        "name": "myapp_db",
    },
}

with open("config.json", "w") as f:
    json.dump(app_config, f, indent=4)

print("config.json created!")
print()

# STEP 4: Reading JSON from a file (json.load)
print("--- json.load() -- Read JSON file into Python ---")
with open("config.json", "r") as f:
    loaded_config = json.load(f)

print(f"App name: {loaded_config['app_name']}")
print(f"Version: {loaded_config['version']}")
print(f"Database host: {loaded_config['database']['host']}")
print(f"Type: {type(loaded_config)}")
print()


# =====================
# PART 3: PRACTICAL EXAMPLES
# =====================
print("=" * 50)
print("PART 3: PRACTICAL EXAMPLES")
print("=" * 50)
print()

# Example 1: Save and load user preferences
print("--- Example: Save/Load User Preferences ---")

def save_preferences(prefs, filename="preferences.json"):
    with open(filename, "w") as f:
        json.dump(prefs, f, indent=2)
    print(f"  Preferences saved to {filename}")

def load_preferences(filename="preferences.json"):
    with open(filename, "r") as f:
        return json.load(f)

my_prefs = {
    "color_scheme": "monokai",
    "auto_save": True,
    "tab_size": 4,
    "recent_files": ["main.py", "utils.py", "test.py"],
}

save_preferences(my_prefs)
loaded = load_preferences()
print(f"  Loaded color scheme: {loaded['color_scheme']}")
print()

# Example 2: High scores (read, update, save)
print("--- Example: High Scores System ---")

scores = [
    {"name": "Alice", "score": 9500},
    {"name": "Bob", "score": 8700},
    {"name": "Charlie", "score": 7200},
]

# Save scores
with open("highscores.json", "w") as f:
    json.dump(scores, f, indent=2)

# Load and add a new score
with open("highscores.json", "r") as f:
    scores = json.load(f)

scores.append({"name": "Diana", "score": 9800})
scores.sort(key=lambda x: x["score"], reverse=True)  # Sort by score

# Save updated scores
with open("highscores.json", "w") as f:
    json.dump(scores, f, indent=2)

print("  Updated high scores:")
for i, entry in enumerate(scores, start=1):
    print(f"    {i}. {entry['name']}: {entry['score']}")
print()


# --- WHAT JUST HAPPENED? ---
#
# CSV MODULE:
#
# csv.writer(file)
#   - Creates a writer object that can write rows to a CSV file.
#   - writer.writerow([...]) writes one row (a list of values).
#   - newline="" in open() prevents extra blank lines on Windows.
#
# csv.reader(file)
#   - Creates a reader object you can loop over.
#   - Each row comes back as a LIST of strings.
#   - Even numbers come back as strings! ("20", not 20)
#
# csv.DictReader(file)
#   - Like reader, but each row is a DICTIONARY.
#   - The keys come from the header row.
#   - Much easier to work with: row["Name"] instead of row[0].
#
# csv.DictWriter(file, fieldnames=[...])
#   - Writes dictionaries as CSV rows.
#   - writeheader() writes the column names.
#   - writerow(dict) writes one dictionary as a row.
#
# JSON MODULE (The Four Functions):
#
# json.dumps(data)    -- "dump string"
#   - Converts Python data to a JSON STRING.
#   - Python dict -> JSON string.
#   - indent=4 makes it pretty-printed.
#   - The "s" stands for "string."
#
# json.loads(string)  -- "load string"
#   - Converts a JSON STRING back to Python data.
#   - JSON string -> Python dict/list.
#   - The "s" stands for "string."
#
# json.dump(data, file)   -- "dump to file"
#   - Writes Python data directly to a FILE as JSON.
#   - Like dumps() but goes straight to a file.
#
# json.load(file)         -- "load from file"
#   - Reads JSON from a FILE and converts to Python data.
#   - Like loads() but reads from a file.
#
# MEMORY TRICK:
#   - With "s" (dumps/loads) = works with Strings
#   - Without "s" (dump/load) = works with Files
#
# JSON TYPE MAPPING:
#   Python          ->  JSON
#   dict            ->  object { }
#   list            ->  array [ ]
#   str             ->  string "..."
#   int, float      ->  number
#   True            ->  true
#   False           ->  false
#   None            ->  null


# --- KEY TAKEAWAYS ---
# 1. CSV files are like simple spreadsheets -- rows and columns.
# 2. Use csv.reader/csv.writer for basic CSV operations.
# 3. Use csv.DictReader/csv.DictWriter for dictionary-style access.
# 4. JSON is the go-to format for structured data and config files.
# 5. json.dumps()/json.loads() work with strings (note the "s").
# 6. json.dump()/json.load() work with files (no "s").
# 7. Use indent=4 in json.dump()/json.dumps() for readable output.
# 8. Always use newline="" when opening CSV files for writing.


# --- TRY IT YOURSELF ---
# Challenge 1: Create a CSV file with 5 of your favorite movies
#              (columns: Title, Year, Rating). Read it back and print
#              each movie using DictReader.
#
# Challenge 2: Create a JSON file that stores your personal "settings"
#              (name, favorite color, volume level, etc.). Load it back
#              and print each setting.
#
# Challenge 3: Read the students.csv file we created, and convert the
#              data into a JSON file called "students.json".
