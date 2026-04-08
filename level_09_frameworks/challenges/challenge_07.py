# ============================================
# Level 9 - Challenge 7: SQLAlchemy ORM CRUD
# ============================================
# Rewrite the SQLite CRUD from Challenge 6 using SQLAlchemy.
#
# Skills tested:
# - Defining SQLAlchemy models
# - Creating an engine and session
# - CRUD operations with the ORM
# - Filtering and querying
# ============================================

# INSTRUCTIONS:
# Rewrite the student database from Challenge 6, but this time
# use SQLAlchemy ORM instead of raw SQL.
#
# Step 1: Define a Student model with:
#   - id (Integer, primary key, autoincrement)
#   - name (String(100), not nullable)
#   - age (Integer, not nullable)
#   - grade (String(5), default "A")
#   - email (String(200), unique, nullable)
#
# Step 2: Complete each function using SQLAlchemy ORM operations.
#
# Install: pip install sqlalchemy
# Run: python challenge_07.py

import os
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# ---- Database Setup ----
db_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "challenge_07.db"
)
if os.path.exists(db_path):
    os.remove(db_path)

engine = create_engine(f"sqlite:///{db_path}", echo=False)
Base = declarative_base()
Session = sessionmaker(bind=engine)


# ---- Task 1: Define the Student Model ----

# class Student(Base):
#     __tablename__ = "students"
#     YOUR CODE HERE
#
#     def __repr__(self):
#         return f"<Student(id={self.id}, name='{self.name}', grade='{self.grade}')>"
#
#     def to_dict(self):
#         return {
#             "id": self.id,
#             "name": self.name,
#             "age": self.age,
#             "grade": self.grade,
#             "email": self.email,
#         }


# Uncomment the next line after defining the Student model:
# Base.metadata.create_all(engine)


def get_session():
    """Return a new session."""
    return Session()


def add_student(session, name, age, grade="A", email=None):
    """
    Task 2: Add a student and return the Student object (with id assigned).
    Hint: session.add(student), session.commit()
    """
    # YOUR CODE HERE
    pass


def add_many_students(session, students_data):
    """
    Task 3: Add multiple students.
    students_data is a list of dicts: [{"name": ..., "age": ..., "grade": ..., "email": ...}]
    Return the number of students added.
    """
    # YOUR CODE HERE
    pass


def get_all_students(session):
    """
    Task 4: Return all students as a list of dictionaries.
    Hint: session.query(Student).all()
    """
    # YOUR CODE HERE
    pass


def get_student_by_id(session, student_id):
    """
    Task 5: Return a student dict by ID, or None if not found.
    Hint: session.get(Student, student_id)
    """
    # YOUR CODE HERE
    pass


def get_students_by_grade(session, grade):
    """
    Task 6: Return all students with the given grade as a list of dicts.
    Hint: session.query(Student).filter(Student.grade == grade).all()
    """
    # YOUR CODE HERE
    pass


def update_student_grade(session, student_id, new_grade):
    """
    Task 7: Update a student's grade. Return True if found, False if not.
    Hint: Get the student, change student.grade, commit.
    """
    # YOUR CODE HERE
    pass


def delete_student(session, student_id):
    """
    Task 8: Delete a student. Return True if found and deleted, False if not.
    Hint: session.delete(student), session.commit()
    """
    # YOUR CODE HERE
    pass


def count_students(session):
    """
    Task 9: Return the total number of students.
    Hint: session.query(Student).count()
    """
    # YOUR CODE HERE
    pass


def search_students(session, name_pattern):
    """
    Task 10: Search for students whose name contains the pattern.
    Return a list of dicts.
    Hint: Student.name.like(f"%{name_pattern}%")
    """
    # YOUR CODE HERE
    pass


# ---- Test Runner ----
if __name__ == "__main__":
    print("=" * 50)
    print("CHALLENGE 7: SQLAlchemy ORM CRUD")
    print("=" * 50)

    session = get_session()
    passed = 0
    total = 10

    # Task 1: Model definition (checked by creating a student)
    try:
        # This will fail if the model isn't defined or table not created
        test = session.query(Student).all()  # noqa: F821
        print("[x] Task 1: Student model -- PASSED")
        passed += 1
    except Exception as e:
        print(f"[ ] Task 1: Student model -- ERROR: {e}")
        print("    Define the Student class and uncomment Base.metadata.create_all(engine)")
        print(f"\nScore: {passed}/{total}")
        exit()

    # Task 2: Add student
    try:
        s = add_student(session, "Alice", 20, "A", "alice@example.com")
        if s and hasattr(s, "id") and s.id > 0:
            print(f"[x] Task 2: Add student -- PASSED (id={s.id})")
            passed += 1
        else:
            print("[ ] Task 2: Add student -- FAILED")
    except Exception as e:
        print(f"[ ] Task 2: Add student -- ERROR: {e}")

    # Task 3: Add many
    try:
        students_data = [
            {"name": "Bob", "age": 21, "grade": "B", "email": "bob@example.com"},
            {"name": "Charlie", "age": 19, "grade": "A", "email": "charlie@example.com"},
            {"name": "Diana", "age": 22, "grade": "A", "email": "diana@example.com"},
            {"name": "Eve", "age": 20, "grade": "C", "email": "eve@example.com"},
        ]
        count = add_many_students(session, students_data)
        if count == 4:
            print(f"[x] Task 3: Add many -- PASSED ({count} added)")
            passed += 1
        else:
            print(f"[ ] Task 3: Add many -- FAILED (expected 4, got {count})")
    except Exception as e:
        print(f"[ ] Task 3: Add many -- ERROR: {e}")

    # Task 4: Get all
    try:
        all_students = get_all_students(session)
        if all_students and len(all_students) == 5 and isinstance(all_students[0], dict):
            print(f"[x] Task 4: Get all -- PASSED ({len(all_students)} students)")
            passed += 1
        else:
            print(f"[ ] Task 4: Get all -- FAILED")
    except Exception as e:
        print(f"[ ] Task 4: Get all -- ERROR: {e}")

    # Task 5: Get by ID
    try:
        student = get_student_by_id(session, 1)
        if student and student["name"] == "Alice":
            print(f"[x] Task 5: Get by ID -- PASSED (found {student['name']})")
            passed += 1
        else:
            print("[ ] Task 5: Get by ID -- FAILED")
    except Exception as e:
        print(f"[ ] Task 5: Get by ID -- ERROR: {e}")

    # Task 6: Get by grade
    try:
        a_students = get_students_by_grade(session, "A")
        if a_students and len(a_students) == 3:
            print(f"[x] Task 6: Get by grade -- PASSED ({len(a_students)} grade-A)")
            passed += 1
        else:
            print(f"[ ] Task 6: Get by grade -- FAILED (expected 3)")
    except Exception as e:
        print(f"[ ] Task 6: Get by grade -- ERROR: {e}")

    # Task 7: Update grade
    try:
        updated = update_student_grade(session, 2, "A+")
        student = get_student_by_id(session, 2)
        if updated and student and student["grade"] == "A+":
            print("[x] Task 7: Update grade -- PASSED")
            passed += 1
        else:
            print("[ ] Task 7: Update grade -- FAILED")
    except Exception as e:
        print(f"[ ] Task 7: Update grade -- ERROR: {e}")

    # Task 8: Delete
    try:
        deleted = delete_student(session, 5)
        gone = get_student_by_id(session, 5)
        if deleted and gone is None:
            print("[x] Task 8: Delete -- PASSED")
            passed += 1
        else:
            print("[ ] Task 8: Delete -- FAILED")
    except Exception as e:
        print(f"[ ] Task 8: Delete -- ERROR: {e}")

    # Task 9: Count
    try:
        count = count_students(session)
        if count == 4:
            print(f"[x] Task 9: Count -- PASSED ({count} students)")
            passed += 1
        else:
            print(f"[ ] Task 9: Count -- FAILED (expected 4, got {count})")
    except Exception as e:
        print(f"[ ] Task 9: Count -- ERROR: {e}")

    # Task 10: Search
    try:
        results = search_students(session, "li")
        names = [s["name"] for s in results] if results else []
        if "Alice" in names and "Charlie" in names:
            print(f"[x] Task 10: Search -- PASSED (found {names})")
            passed += 1
        else:
            print(f"[ ] Task 10: Search -- FAILED (got {names})")
    except Exception as e:
        print(f"[ ] Task 10: Search -- ERROR: {e}")

    print(f"\nScore: {passed}/{total}")
    session.close()
