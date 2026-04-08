# ============================================
# Level 9 - Challenge 6: SQLite CRUD with Raw SQL
# ============================================
# Create a SQLite database and perform CRUD operations.
#
# Skills tested:
# - Creating a SQLite database and table
# - INSERT, SELECT, UPDATE, DELETE operations
# - Parameterized queries (? placeholders)
# - Using sqlite3.Row for named columns
# ============================================

# INSTRUCTIONS:
# Complete each function below. Each function performs a
# specific database operation on a "students" table.
#
# Table schema:
#   students (
#       id INTEGER PRIMARY KEY AUTOINCREMENT,
#       name TEXT NOT NULL,
#       age INTEGER NOT NULL,
#       grade TEXT DEFAULT 'A',
#       email TEXT UNIQUE
#   )
#
# Run: python challenge_06.py

import sqlite3
import os


def get_connection():
    """Create and return a database connection."""
    db_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "challenge_06.db"
    )
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def create_table(conn):
    """
    Task 1: Create the 'students' table with:
    - id: INTEGER PRIMARY KEY AUTOINCREMENT
    - name: TEXT NOT NULL
    - age: INTEGER NOT NULL
    - grade: TEXT DEFAULT 'A'
    - email: TEXT UNIQUE
    """
    cursor = conn.cursor()
    # YOUR CODE HERE
    # Hint: cursor.execute("CREATE TABLE IF NOT EXISTS ...")
    conn.commit()


def insert_student(conn, name, age, grade="A", email=None):
    """
    Task 2: Insert a single student and return their ID.
    Use parameterized queries (? placeholders)!
    """
    cursor = conn.cursor()
    # YOUR CODE HERE
    # Hint: cursor.execute("INSERT INTO ...", (values,))
    # Hint: return cursor.lastrowid
    conn.commit()


def insert_many_students(conn, students_list):
    """
    Task 3: Insert multiple students at once.
    students_list is a list of tuples: [(name, age, grade, email), ...]
    Return the number of rows inserted.
    """
    cursor = conn.cursor()
    # YOUR CODE HERE
    # Hint: cursor.executemany(...)
    conn.commit()


def get_all_students(conn):
    """
    Task 4: Return all students as a list of dictionaries.
    Each dict should have: id, name, age, grade, email
    """
    cursor = conn.cursor()
    # YOUR CODE HERE
    # Hint: cursor.execute("SELECT * FROM students")
    # Hint: return [dict(row) for row in cursor.fetchall()]
    pass


def get_student_by_id(conn, student_id):
    """
    Task 5: Return a single student by ID as a dictionary.
    Return None if not found.
    """
    cursor = conn.cursor()
    # YOUR CODE HERE
    pass


def get_students_by_grade(conn, grade):
    """
    Task 6: Return all students with the given grade.
    """
    cursor = conn.cursor()
    # YOUR CODE HERE
    pass


def update_student_grade(conn, student_id, new_grade):
    """
    Task 7: Update a student's grade. Return True if updated, False if not found.
    """
    cursor = conn.cursor()
    # YOUR CODE HERE
    # Hint: cursor.rowcount tells you how many rows were affected
    conn.commit()


def delete_student(conn, student_id):
    """
    Task 8: Delete a student by ID. Return True if deleted, False if not found.
    """
    cursor = conn.cursor()
    # YOUR CODE HERE
    conn.commit()


def count_students(conn):
    """
    Task 9: Return the total number of students.
    """
    cursor = conn.cursor()
    # YOUR CODE HERE
    # Hint: SELECT COUNT(*) FROM students
    pass


def search_students(conn, name_pattern):
    """
    Task 10: Search for students whose name contains the pattern.
    Use LIKE with % wildcards.
    """
    cursor = conn.cursor()
    # YOUR CODE HERE
    # Hint: WHERE name LIKE ? with f"%{name_pattern}%"
    pass


# ---- Test Runner ----
if __name__ == "__main__":
    # Clean up previous runs
    db_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "challenge_06.db"
    )
    if os.path.exists(db_path):
        os.remove(db_path)

    conn = get_connection()
    print("=" * 50)
    print("CHALLENGE 6: SQLite CRUD")
    print("=" * 50)

    passed = 0
    total = 10

    # Task 1
    try:
        create_table(conn)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='students'")
        if cursor.fetchone():
            print("[x] Task 1: Create table -- PASSED")
            passed += 1
        else:
            print("[ ] Task 1: Create table -- FAILED (table not found)")
    except Exception as e:
        print(f"[ ] Task 1: Create table -- ERROR: {e}")

    # Task 2
    try:
        sid = insert_student(conn, "Alice", 20, "A", "alice@example.com")
        if sid and sid > 0:
            print(f"[x] Task 2: Insert student -- PASSED (id={sid})")
            passed += 1
        else:
            print("[ ] Task 2: Insert student -- FAILED")
    except Exception as e:
        print(f"[ ] Task 2: Insert student -- ERROR: {e}")

    # Task 3
    try:
        students = [
            ("Bob", 21, "B", "bob@example.com"),
            ("Charlie", 19, "A", "charlie@example.com"),
            ("Diana", 22, "A", "diana@example.com"),
            ("Eve", 20, "C", "eve@example.com"),
        ]
        count = insert_many_students(conn, students)
        if count == 4:
            print(f"[x] Task 3: Insert many -- PASSED (inserted {count})")
            passed += 1
        else:
            print(f"[ ] Task 3: Insert many -- FAILED (expected 4, got {count})")
    except Exception as e:
        print(f"[ ] Task 3: Insert many -- ERROR: {e}")

    # Task 4
    try:
        all_students = get_all_students(conn)
        if all_students and len(all_students) == 5 and isinstance(all_students[0], dict):
            print(f"[x] Task 4: Get all -- PASSED ({len(all_students)} students)")
            passed += 1
        else:
            print(f"[ ] Task 4: Get all -- FAILED (got {all_students})")
    except Exception as e:
        print(f"[ ] Task 4: Get all -- ERROR: {e}")

    # Task 5
    try:
        student = get_student_by_id(conn, 1)
        if student and student["name"] == "Alice":
            print(f"[x] Task 5: Get by ID -- PASSED (found {student['name']})")
            passed += 1
        else:
            print(f"[ ] Task 5: Get by ID -- FAILED")
    except Exception as e:
        print(f"[ ] Task 5: Get by ID -- ERROR: {e}")

    # Task 6
    try:
        a_students = get_students_by_grade(conn, "A")
        if a_students and len(a_students) == 3:
            print(f"[x] Task 6: Get by grade -- PASSED ({len(a_students)} grade-A students)")
            passed += 1
        else:
            print(f"[ ] Task 6: Get by grade -- FAILED (expected 3, got {len(a_students) if a_students else 0})")
    except Exception as e:
        print(f"[ ] Task 6: Get by grade -- ERROR: {e}")

    # Task 7
    try:
        updated = update_student_grade(conn, 2, "A+")
        student = get_student_by_id(conn, 2)
        if updated and student and student["grade"] == "A+":
            print(f"[x] Task 7: Update grade -- PASSED")
            passed += 1
        else:
            print(f"[ ] Task 7: Update grade -- FAILED")
    except Exception as e:
        print(f"[ ] Task 7: Update grade -- ERROR: {e}")

    # Task 8
    try:
        deleted = delete_student(conn, 5)
        still_there = get_student_by_id(conn, 5)
        if deleted and still_there is None:
            print(f"[x] Task 8: Delete -- PASSED")
            passed += 1
        else:
            print(f"[ ] Task 8: Delete -- FAILED")
    except Exception as e:
        print(f"[ ] Task 8: Delete -- ERROR: {e}")

    # Task 9
    try:
        count = count_students(conn)
        if count == 4:
            print(f"[x] Task 9: Count -- PASSED ({count} students)")
            passed += 1
        else:
            print(f"[ ] Task 9: Count -- FAILED (expected 4, got {count})")
    except Exception as e:
        print(f"[ ] Task 9: Count -- ERROR: {e}")

    # Task 10
    try:
        results = search_students(conn, "li")
        names = [s["name"] for s in results] if results else []
        if "Alice" in names and "Charlie" in names:
            print(f"[x] Task 10: Search -- PASSED (found {names})")
            passed += 1
        else:
            print(f"[ ] Task 10: Search -- FAILED (got {names})")
    except Exception as e:
        print(f"[ ] Task 10: Search -- ERROR: {e}")

    print(f"\nScore: {passed}/{total}")
    conn.close()
