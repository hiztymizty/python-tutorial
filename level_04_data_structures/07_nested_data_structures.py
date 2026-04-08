# ============================================
# Level 4 - Lesson 7: Nested Data Structures
# ============================================
# Real-life analogy: Think of a filing cabinet (dictionary)
# where each drawer (key) contains a folder (list or dict)
# full of documents. Data in the real world is almost never
# flat -- it's layers inside layers, like a Russian nesting
# doll. A school has classrooms, each classroom has students,
# each student has grades in multiple subjects.
#
# What you'll learn:
# - Lists of lists (2D grid/table)
# - Lists of dictionaries (like database records)
# - Dictionaries of lists
# - Dictionaries of dictionaries
# - Accessing nested data
# - Looping through nested structures
# - Real-world example: student gradebook
# ============================================


# --- THE CODE ---

# ---- Lists of lists (2D grid) ----
# Think of a spreadsheet or a tic-tac-toe board.

print("--- Lists of lists (2D grid) ---")

# A 3x3 tic-tac-toe board
board = [
    ["X", "O", "X"],
    ["O", "X", "O"],
    ["O", "X", "X"],
]

# Accessing: board[row][column]
print("Top-left:", board[0][0])      # X
print("Center:", board[1][1])        # X
print("Bottom-right:", board[2][2])  # X

# Printing the board nicely
print("\nTic-Tac-Toe Board:")
for row in board:
    print(" | ".join(row))
    # X | O | X
    # O | X | O
    # O | X | X

# A table of data (like a spreadsheet)
print("\n--- Table of data ---")
sales = [
    ["Product", "Price", "Quantity"],  # Header row
    ["Widget", 9.99, 150],
    ["Gadget", 24.99, 75],
    ["Doohickey", 4.99, 300],
]

# Print as a table
for row in sales:
    print(f"  {str(row[0]):12} {str(row[1]):10} {str(row[2]):10}")


# ---- Lists of dictionaries (like database records) ----
# This is one of the MOST COMMON patterns in Python!
# Each dictionary is one "record" (like a row in a database).

print("\n--- Lists of dictionaries ---")
students = [
    {"name": "Alice", "age": 20, "major": "Computer Science"},
    {"name": "Bob", "age": 22, "major": "Mathematics"},
    {"name": "Charlie", "age": 21, "major": "Physics"},
    {"name": "Diana", "age": 20, "major": "Computer Science"},
]

# Access a specific student
print("First student:", students[0])
print("First student's name:", students[0]["name"])  # Alice
print("Second student's major:", students[1]["major"])  # Mathematics

# Loop through all students
print("\nAll students:")
for student in students:
    print(f"  {student['name']}, age {student['age']}, studying {student['major']}")

# Filter: find all CS students
cs_students = []
for student in students:
    if student["major"] == "Computer Science":
        cs_students.append(student["name"])
print(f"\nCS students: {cs_students}")


# ---- Dictionaries of lists ----
# A dictionary where each value is a list.
# Think of a teacher's class roster: subject -> list of students.

print("\n--- Dictionaries of lists ---")
class_roster = {
    "Math 101": ["Alice", "Bob", "Charlie"],
    "English 200": ["Diana", "Eve", "Alice"],
    "Science 150": ["Bob", "Charlie", "Frank"],
}

# Access a specific class
print("Math 101 students:", class_roster["Math 101"])
print("First student in Math:", class_roster["Math 101"][0])  # Alice

# Add a student to a class
class_roster["Math 101"].append("Grace")
print("Math 101 after adding Grace:", class_roster["Math 101"])

# Loop through all classes
print("\nAll classes:")
for subject, students_list in class_roster.items():
    print(f"  {subject}: {', '.join(students_list)} ({len(students_list)} students)")

# Practical: find which classes Alice is in
alice_classes = []
for subject, students_list in class_roster.items():
    if "Alice" in students_list:
        alice_classes.append(subject)
print(f"\nAlice's classes: {alice_classes}")


# ---- Dictionaries of dictionaries ----
# Think of a config file or user profiles.

print("\n--- Dictionaries of dictionaries ---")
users = {
    "alice99": {
        "name": "Alice Johnson",
        "email": "alice@example.com",
        "age": 25,
        "active": True,
    },
    "bob_dev": {
        "name": "Bob Smith",
        "email": "bob@example.com",
        "age": 30,
        "active": False,
    },
    "charlie_x": {
        "name": "Charlie Brown",
        "email": "charlie@example.com",
        "age": 22,
        "active": True,
    },
}

# Access nested data: dict[key1][key2]
print("Alice's email:", users["alice99"]["email"])
print("Bob's age:", users["bob_dev"]["age"])
print("Is Charlie active?", users["charlie_x"]["active"])

# Update nested data
users["bob_dev"]["active"] = True
print("Bob is now active:", users["bob_dev"]["active"])

# Loop through users
print("\nActive users:")
for username, info in users.items():
    if info["active"]:
        print(f"  @{username} - {info['name']} ({info['email']})")


# ---- Accessing deeply nested data ----
print("\n--- Deeply nested data ---")
company = {
    "name": "TechCorp",
    "departments": {
        "engineering": {
            "manager": "Alice",
            "teams": {
                "frontend": ["Dave", "Eve"],
                "backend": ["Frank", "Grace"],
            },
        },
        "marketing": {
            "manager": "Bob",
            "teams": {
                "digital": ["Henry", "Ivy"],
                "print": ["Jack"],
            },
        },
    },
}

# Navigate step by step:
print("Company:", company["name"])
print("Engineering manager:", company["departments"]["engineering"]["manager"])
print("Frontend team:", company["departments"]["engineering"]["teams"]["frontend"])
print("First frontend dev:", company["departments"]["engineering"]["teams"]["frontend"][0])

# When it gets this deep, it helps to break it into steps:
eng = company["departments"]["engineering"]
backend_team = eng["teams"]["backend"]
print(f"Backend team: {backend_team}")


# ---- Real-world example: Student Gradebook ----
print("\n" + "=" * 50)
print("REAL-WORLD EXAMPLE: Student Gradebook")
print("=" * 50)

gradebook = [
    {
        "name": "Alice",
        "grades": {"math": 92, "english": 88, "science": 95},
    },
    {
        "name": "Bob",
        "grades": {"math": 78, "english": 85, "science": 72},
    },
    {
        "name": "Charlie",
        "grades": {"math": 95, "english": 92, "science": 88},
    },
    {
        "name": "Diana",
        "grades": {"math": 65, "english": 70, "science": 80},
    },
]

# Print each student's grades and average
print("\nStudent Report Card:")
print("-" * 45)

for student in gradebook:
    name = student["name"]
    grades = student["grades"]
    average = sum(grades.values()) / len(grades)

    print(f"\n  {name}:")
    for subject, score in grades.items():
        status = "PASS" if score >= 70 else "FAIL"
        print(f"    {subject:10}: {score:3} ({status})")
    print(f"    {'Average':10}: {average:.1f}")

# Find the best student overall
print("\n" + "-" * 45)
best_student = ""
best_average = 0

for student in gradebook:
    avg = sum(student["grades"].values()) / len(student["grades"])
    if avg > best_average:
        best_average = avg
        best_student = student["name"]

print(f"Top student: {best_student} (average: {best_average:.1f})")

# Find the highest score in each subject
print("\nHighest score per subject:")
subjects = ["math", "english", "science"]
for subject in subjects:
    best = ""
    best_score = 0
    for student in gradebook:
        if student["grades"][subject] > best_score:
            best_score = student["grades"][subject]
            best = student["name"]
    print(f"  {subject:10}: {best} ({best_score})")


# --- WHAT JUST HAPPENED? ---
#
# 1. Lists of lists: like a 2D grid or spreadsheet.
#    Access with double indexing: grid[row][col].
#
# 2. Lists of dictionaries: like database records.
#    Each dict is one record. The most common pattern for structured data.
#    Access: records[index]["key"]
#
# 3. Dictionaries of lists: grouped data.
#    One key maps to multiple values (like classes -> students).
#    Access: data["key"][index]
#
# 4. Dictionaries of dictionaries: hierarchical data.
#    Like user profiles or configuration files.
#    Access: data["key1"]["key2"]
#
# 5. We built a real gradebook combining lists and dictionaries,
#    demonstrating how to navigate, filter, and compute with
#    nested structures.


# --- KEY TAKEAWAYS ---
#
# 1. Real-world data is almost always nested (layers inside layers).
# 2. List of dicts is the most common pattern (like JSON data).
# 3. Access nested data by chaining brackets: data[key1][key2][index].
# 4. When nesting gets deep, save intermediate results to variables.
# 5. Use nested loops to process nested structures.
# 6. Build complex structures step by step -- start simple, add layers.


# --- TRY IT YOURSELF ---
#
# 1. Create a 3x3 grid filled with numbers 1-9.
#    Print it as a grid (3 rows of 3 numbers).
#    Access and print the center number.
#
# 2. Create a list of dictionaries representing 3 books.
#    Each book should have: title, author, year, pages.
#    Loop through and print books published after 2000.
#
# 3. Create a dictionary where keys are movie genres
#    and values are lists of movie titles.
#    Print all movies in the "comedy" genre.
#
# 4. Create a nested dictionary for a restaurant menu:
#    Categories (appetizers, mains, desserts) each contain
#    items with prices. Print the full menu with totals per category.
#
# 5. Extend the gradebook example: add a new student,
#    add a new subject to all students, and find the student
#    with the lowest average.
