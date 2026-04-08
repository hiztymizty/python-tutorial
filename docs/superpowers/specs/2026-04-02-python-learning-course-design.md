# Python Learning Course — Design Spec

## Context

A complete beginner wants to learn Python from zero to intermediate level, including popular frameworks and full-stack development with React. The course should be hands-on, code-first, with comprehensive explanations using simple language and real-life analogies.

## User Profile

- **Experience:** Complete programming beginner
- **Learning style:** Code first, then explain line by line
- **Goals:** Learn Python basics through intermediate + full-stack web development
- **Exercise preference:** Mini challenges per lesson + capstone project per level
- **Frontend choice:** React (with comprehensive JS/React coverage for beginners)

## Course Structure — 10 Levels

### Level 1: Hello Python
**Goal:** Get Python running and write your first program.

**Lessons:**
1. What is Python and why learn it
2. Installing Python & setting up VS Code
3. Running your first script (`hello_world.py`)
4. `print()` — displaying output (different formats, f-strings intro)
5. Comments — single-line (`#`) and multi-line (`"""`)
6. How Python reads your code (top to bottom, line by line)

**Capstone:** A self-introduction program that prints formatted personal info

---

### Level 2: Variables & Data Types
**Goal:** Understand how Python stores and works with data.

**Lessons:**
1. Variables — what they are (analogy: labeled boxes holding stuff)
2. Strings — creating, concatenation, slicing, common methods (`.upper()`, `.lower()`, `.strip()`, `.replace()`, `.split()`, `.find()`, `.format()`, f-strings)
3. Numbers — int, float, arithmetic operators (`+`, `-`, `*`, `/`, `//`, `%`, `**`)
4. Booleans — True/False, truthy/falsy values
5. Type conversion — `int()`, `str()`, `float()`, `bool()`
6. User input — `input()` function, converting input types
7. String formatting deep dive — f-strings, `.format()`, old `%` style
8. Variable naming rules and conventions (snake_case)

**Capstone:** A personal calculator that takes user input and performs operations

---

### Level 3: Control Flow
**Goal:** Make your programs make decisions and repeat actions.

**Lessons:**
1. Comparison operators (`==`, `!=`, `<`, `>`, `<=`, `>=`)
2. `if`, `elif`, `else` — decision making (analogy: traffic signals)
3. Logical operators (`and`, `or`, `not`)
4. Nested conditions
5. `for` loops — iterating over sequences (analogy: assembly line)
6. `range()` function
7. `while` loops — repeating until a condition is met
8. `break`, `continue`, `pass`
9. Nested loops
10. `match`/`case` (Python 3.10+ pattern matching)

**Capstone:** A number guessing game with hints and attempt tracking

---

### Level 4: Data Structures
**Goal:** Organize and manage collections of data.

**Lessons:**
1. Lists — creating, indexing, slicing, methods (`.append()`, `.insert()`, `.remove()`, `.pop()`, `.sort()`, `.reverse()`, `.extend()`, `.index()`, `.count()`)
2. List iteration and unpacking
3. Tuples — immutable sequences, when to use them
4. Dictionaries — key-value pairs (analogy: phonebook), methods (`.get()`, `.keys()`, `.values()`, `.items()`, `.update()`, `.pop()`)
5. Sets — unique collections, set operations (union, intersection, difference)
6. Nesting data structures (lists of dicts, dicts of lists, etc.)
7. Common patterns: searching, filtering, transforming collections
8. `in` keyword, `len()`, `enumerate()`, `zip()`

**Capstone:** A contact book app (add, search, update, delete contacts)

---

### Level 5: Functions & Modules
**Goal:** Write reusable code and organize your programs.

**Lessons:**
1. What are functions (analogy: recipes)
2. Defining functions with `def`
3. Parameters vs arguments, default values
4. `return` statement, multiple return values
5. `*args` and `**kwargs`
6. Variable scope — local vs global
7. Docstrings
8. Lambda functions (brief intro)
9. Importing modules — `import`, `from...import`, `as`
10. Standard library highlights: `math`, `random`, `os`, `sys`, `datetime`
11. Creating your own modules and packages
12. `if __name__ == "__main__":`

**Capstone:** A quiz game engine — functions for loading questions, scoring, displaying results, using your own module

---

### Level 6: Object-Oriented Programming
**Goal:** Model real-world things in code using classes and objects.

**Lessons:**
1. What is OOP (analogy: blueprint for a house)
2. Classes and objects — `class`, `__init__`, `self`
3. Attributes (instance vs class)
4. Methods (instance, class, static)
5. Encapsulation — public, private (`_`, `__`), property decorators
6. Inheritance — parent/child classes, `super()`
7. Method overriding
8. Polymorphism
9. Magic/dunder methods (`__str__`, `__repr__`, `__len__`, `__eq__`, etc.)
10. Composition vs inheritance

**Capstone:** A library management system — Book, Member, Library classes

---

### Level 7: Intermediate Python
**Goal:** Write more Pythonic and robust code.

**Lessons:**
1. File I/O — reading/writing text files, CSV, JSON
2. `with` statement (context managers)
3. Error handling — `try`, `except`, `else`, `finally`, custom exceptions
4. List comprehensions
5. Dictionary and set comprehensions
6. Generators and `yield`
7. Decorators (analogy: gift wrapping)
8. `map()`, `filter()`, `reduce()`
9. Regular expressions basics (`re` module)
10. Type hints / annotations

**Capstone:** A log file analyzer — reads files, uses regex, handles errors, uses comprehensions

---

### Level 8: Working with Packages
**Goal:** Use the Python ecosystem and work with external services.

**Lessons:**
1. Virtual environments — `venv` (analogy: separate toolboxes)
2. `pip` — installing, uninstalling, `requirements.txt`, `pip freeze`
3. `requests` library — making HTTP requests
4. JSON handling — `json` module deep dive
5. Working with REST APIs — GET, POST, PUT, DELETE
6. `os` and `pathlib` — file system operations
7. `datetime` — dates, times, formatting, timezones
8. Environment variables and `.env` files (`python-dotenv`)
9. Introduction to `asyncio` — basic async/await concepts

**Capstone:** A weather app that fetches data from a public API, caches results in JSON

---

### Level 9: Web Frameworks & Automation
**Goal:** Build web applications and automate tasks with Python.

**Lessons:**
1. How the web works — HTTP, request/response, status codes, headers
2. Flask — routes, templates, request handling, basic CRUD
3. FastAPI — routes, automatic docs, Pydantic models, async support
4. SQLAlchemy — ORM basics, models, CRUD operations
5. Database basics — SQLite, connecting Python to databases
6. BeautifulSoup — web scraping (parsing HTML, extracting data)
7. Building a REST API — endpoints, JSON responses, error handling
8. API authentication basics (API keys, tokens)
9. Testing APIs with tools (Postman, curl, httpie)

**Capstone:** A bookmark manager API (FastAPI + SQLAlchemy + SQLite) with full CRUD

---

### Level 10: Full-Stack Development
**Goal:** Build a complete web application with Python backend and React frontend.

**Lessons:**
1. JavaScript essentials — variables (`let`/`const`), data types, functions, arrays, objects
2. JavaScript essentials — DOM manipulation, events, async/await, fetch API
3. What is React and why use it
4. Setting up a React project (Vite)
5. Components, JSX, props
6. State management (`useState`, `useEffect`)
7. Handling events and forms in React
8. Fetching data from an API (`fetch`, `axios`)
9. React Router basics (pages/navigation)
10. Connecting React frontend to FastAPI backend
11. CORS — what it is and how to handle it
12. Full-stack project architecture
13. Basic deployment concepts (overview of options)

**Capstone:** A full-stack task manager — React frontend + FastAPI backend + SQLite database

---

## File Organization

```
python_tutorial/
├── level_01_hello_python/
│   ├── README.md                    # Level overview, goals, analogies
│   ├── 01_what_is_python.py
│   ├── 02_installing_python.py
│   ├── ...
│   ├── challenges/                  # Mini exercises per lesson
│   │   ├── challenge_01.py
│   │   └── ...
│   └── capstone/                    # Level project
│       ├── README.md                # Project description and requirements
│       └── main.py                  # Starter/solution file
├── level_02_variables_and_types/
│   └── ... (same structure)
├── level_03_control_flow/
├── level_04_data_structures/
├── level_05_functions_and_modules/
├── level_06_oop/
├── level_07_intermediate/
├── level_08_packages_and_apis/
├── level_09_frameworks/
├── level_10_fullstack/
│   ├── README.md
│   ├── 01_js_essentials_basics.md   # JS/React lessons use .md format
│   ├── ...
│   ├── frontend/                    # React app (Vite)
│   ├── backend/                     # FastAPI app
│   └── capstone/
│       ├── frontend/
│       └── backend/
└── docs/
    ├── setup_guide.md               # Installing Python, VS Code, Node.js
    ├── python_cheatsheet.md         # Quick syntax reference
    ├── glossary.md                  # All terms explained plainly
    └── js_react_cheatsheet.md       # JS/React quick reference
```

## Lesson File Format

Each `.py` lesson file follows this structure:

```python
# ============================================
# Level X - Lesson Y: Topic Name
# ============================================
# Real-life analogy: [analogy for the whole topic]
#
# What you'll learn:
# - Point 1
# - Point 2
# ============================================

# --- THE CODE ---
name = "Alice"
age = 25
print(f"My name is {name} and I am {age} years old.")

# --- WHAT JUST HAPPENED? ---
# Line by line:
# name = "Alice"
#   We created a variable called 'name' and stored "Alice" in it.
#   Think of it like writing "Alice" on a sticky note and
#   sticking it on a box labeled 'name'.
#
# age = 25
#   Same idea — a box labeled 'age' now holds the number 25.
#
# print(f"My name is {name}...")
#   print() displays text on screen. The 'f' before the quotes means
#   'formatted string' — it lets us put variables inside {} curly braces.
#   Python swaps {name} with "Alice" and {age} with 25.

# --- KEY TAKEAWAYS ---
# 1. Variables store data. You pick the name, Python stores the value.
# 2. f-strings let you embed variables directly in text.
# 3. print() is how you show output to the user.

# --- TRY IT YOURSELF ---
# Challenge 1: Create a variable for your favorite food and print it
# Challenge 2: Create two number variables and print their sum
```

For Level 10 JavaScript/React lessons, the format uses `.md` files with embedded code blocks instead of `.py` files.

## Documentation Files

### setup_guide.md
- Installing Python (Windows, Mac, Linux)
- Setting up VS Code with Python extension
- How to run a Python script (terminal, VS Code)
- Installing Node.js (for Level 10)
- Creating a React project with Vite

### python_cheatsheet.md
- Syntax quick reference (variables, operators, strings, lists, dicts, etc.)
- Common methods for each data type
- Control flow patterns
- Function syntax
- Class syntax
- File I/O patterns
- Common imports

### glossary.md
- Every programming term used in the course, explained in plain English
- Organized alphabetically
- Cross-referenced (e.g., "see also: function")

### js_react_cheatsheet.md
- JavaScript syntax basics
- React component patterns
- Common hooks (`useState`, `useEffect`)
- Fetch API patterns
- JSX rules

## Design Principles

1. **Code first, explain second** — every lesson shows working code before any theory
2. **Real-life analogies** — every new concept gets an everyday analogy
3. **Simple language** — no jargon without explanation, written for someone who has never coded
4. **Progressive difficulty** — each lesson builds on the previous one
5. **Practice immediately** — mini challenges after every concept, capstone after every level
6. **Comprehensive** — no essential concept left uncovered within the stated scope
7. **Self-contained** — the course materials should be usable on their own without external resources
