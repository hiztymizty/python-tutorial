# Glossary

An alphabetical list of programming terms used in this course. Every definition is written in plain English, as if explaining to someone who has never programmed before.

---

### A

**Algorithm**
A step-by-step set of instructions to solve a problem. Think of it like a recipe -- it tells you exactly what to do, in what order, to get the result you want.

**API (Application Programming Interface)**
A way for two programs to talk to each other. When you use a weather app, the app asks a weather API "What is the temperature in New York?" and the API sends back the answer. Your code can do the same thing.

**Argument**
A value you give to a function when you call it. In `greet("Alice")`, the string `"Alice"` is the argument. Think of it as the ingredient you hand to a recipe.

**Assignment**
Giving a value to a variable. In `x = 5`, you are assigning the value `5` to the variable `x`.

**Async / Asynchronous**
A way to run code that does not block (wait for) other code to finish. Useful when your program needs to wait for something slow, like downloading a file -- it can do other work while waiting.

**Attribute**
A piece of data that belongs to an object. If a `Dog` object has a name, then `name` is an attribute of that dog. You access it with a dot: `my_dog.name`.

---

### B

**Backend**
The part of a program that runs on the server (behind the scenes). Users do not see it directly. It handles things like saving data to a database, checking passwords, and running business logic.

**Boolean**
A data type that can only be `True` or `False`. Named after mathematician George Boole. Used to make decisions in your code, like "Is the user logged in? True or False."

**Bug**
A mistake in your code that causes it to behave in a way you did not expect. The term comes from the early days of computing when an actual moth got stuck in a computer and caused problems.

**Built-in**
Something that comes included with Python -- you do not need to install it. Functions like `print()`, `len()`, and `type()` are built-in.

---

### C

**Callback**
A function that you pass to another function, to be called later. Like leaving a phone number so someone can "call you back."

**Class**
A blueprint for creating objects. A class called `Dog` describes what every dog has (name, breed) and what every dog can do (bark, sit). Each actual dog you create from that blueprint is an object. Example: `class Dog:`.

**CLI (Command Line Interface)**
A way to interact with your computer by typing text commands instead of clicking buttons. The terminal is a CLI.

**Comment**
A note in your code that Python ignores. Comments are for humans to read. They start with `#`. Example: `# This calculates the total price`.

**Compiler**
A program that translates code from a programming language into machine code (the language computers understand) all at once, before running it. Python uses an interpreter instead (see Interpreter).

**Component**
In React, a reusable piece of a user interface. A button, a navigation bar, and a search form can all be components. You build a web page by combining components together.

**Concatenation**
Joining two or more strings together. `"Hello" + " " + "World"` gives `"Hello World"`. Think of it as chaining words together.

**Condition**
A test that is either `True` or `False`. Used in `if` statements to decide what code to run. Example: `if age >= 18:` -- the condition is `age >= 18`.

**Constructor**
A special method that runs automatically when you create a new object from a class. In Python, it is called `__init__`. It sets up the object's starting values.

**CRUD**
Stands for Create, Read, Update, Delete -- the four basic operations you can do with data. Most apps are built around CRUD operations.

---

### D

**Data Structure**
A way of organizing data so you can use it efficiently. Lists, dictionaries, sets, and tuples are all data structures.

**Data Type**
The category of a value. Python's main data types are `str` (text), `int` (whole number), `float` (decimal number), `bool` (True/False), `list`, `dict`, `tuple`, `set`, and `None`.

**Database**
A structured place to store data permanently. Think of it like a very organized spreadsheet that your program can read from and write to.

**Debugging**
The process of finding and fixing bugs (mistakes) in your code. It is like being a detective -- you look at clues (error messages, unexpected behavior) to figure out what went wrong.

**Decorator**
A special function that wraps another function to add extra behavior, without changing the original function. Written with `@` above a function definition. Example: `@property`.

**Default Value**
The value a parameter uses if you do not provide one. In `def greet(name="World"):`, the default value of `name` is `"World"`.

**Dictionary**
A collection of key-value pairs. Like a real dictionary where you look up a word (key) to find its definition (value). Example: `{"name": "Alice", "age": 25}`.

**Docstring**
A string at the beginning of a function, class, or module that describes what it does. Written with triple quotes. Example: `"""This function adds two numbers."""`

**DRY (Don't Repeat Yourself)**
A programming principle that says if you are writing the same code more than once, you should put it in a function or loop instead.

---

### E

**Encapsulation**
Keeping the internal details of an object hidden from the outside. Like a TV remote -- you press buttons (methods) without needing to know the circuits inside.

**Endpoint**
A specific URL where an API can be accessed. Like a specific phone number you call to reach a particular department. Example: `/api/users` might return a list of users.

**Environment Variable**
A value stored in your computer's operating system, not in your code. Often used for secrets like passwords and API keys that you do not want in your source code.

**Exception**
An error that happens while your code is running. Python "raises" an exception when something goes wrong, like dividing by zero. You can "catch" exceptions with `try/except` so your program does not crash.

**Expression**
Any piece of code that produces a value. `2 + 3` is an expression (it produces `5`). `"Hello"` is an expression. `x > 10` is an expression (it produces `True` or `False`).

---

### F

**F-string (Formatted String)**
A way to put variables and expressions inside a string. Start the string with `f` and put variables in curly braces. Example: `f"Hello, {name}!"`.

**Float**
A number with a decimal point. Examples: `3.14`, `0.5`, `-2.7`. The name comes from "floating point," which describes how the decimal point can be in different positions.

**For Loop**
A loop that repeats code a specific number of times or once for each item in a collection. Example: `for fruit in ["apple", "banana"]:` runs the code once for each fruit.

**Framework**
A large collection of pre-written code that provides a structure for building applications. Flask and Django are Python web frameworks. React is a JavaScript framework (technically a library).

**Frontend**
The part of a program that users see and interact with -- the buttons, text, images, and forms on a web page.

**Function**
A reusable block of code that does a specific job. You define it once, then call it whenever you need it. Like a machine: you put something in, it does its work, and gives something back. Example: `def add(a, b): return a + b`.

---

### G

**Generator**
A special kind of function that produces values one at a time, instead of creating them all at once. Uses `yield` instead of `return`. Saves memory when working with large amounts of data.

**Git**
A version control system that keeps track of changes to your code. Think of it like "undo history" for your entire project, plus the ability to work on different versions at the same time.

**GitHub**
A website where people store and share their Git repositories (code projects). It is like social media for programmers.

**Global**
A variable that is defined outside of any function and can be accessed from anywhere in your code. The opposite of local.

---

### H

**HTTP (HyperText Transfer Protocol)**
The rules that web browsers and servers use to communicate. When you visit a website, your browser sends an HTTP request, and the server sends back an HTTP response.

**Hook**
In React, a special function that lets you use features like state in function components. `useState` and `useEffect` are hooks.

---

### I

**IDE (Integrated Development Environment)**
A program that helps you write code, with features like syntax highlighting, error detection, and a built-in terminal. VS Code is a popular IDE (technically a code editor, but with extensions it works like an IDE).

**If Statement**
A way to run code only when a condition is true. Example: `if temperature > 100: print("It's hot!")`. The code inside only runs when the temperature is over 100.

**Immutable**
Something that cannot be changed after it is created. Strings and tuples are immutable in Python. If you "change" a string, Python actually creates a new one.

**Import**
A way to bring code from another file or library into your program. Example: `import random` lets you use the `random` library.

**Index**
The position number of an item in a list or string. In Python, counting starts at 0. So in `["apple", "banana", "cherry"]`, `"apple"` is at index 0, `"banana"` is at index 1.

**Indentation**
The spaces at the beginning of a line of code. Python uses indentation to show which code belongs together (like which code is inside a function or loop). Usually 4 spaces.

**Inheritance**
When a class is based on another class and gets all its features for free. Like how a "Puppy" class can inherit everything from a "Dog" class and then add its own special features.

**Input**
Data that a user gives to a program. The `input()` function lets the user type something in the terminal. Example: `name = input("What is your name? ")`.

**Instance**
A specific object created from a class. If `Dog` is the class (blueprint), then `my_dog = Dog("Rex")` creates an instance of Dog. You can create many instances from one class.

**Integer (int)**
A whole number with no decimal point. Examples: `42`, `0`, `-7`. Short for "integer."

**Interpreter**
A program that reads your code and runs it line by line, on the fly. Python uses an interpreter (unlike compiled languages that translate everything first).

**Iteration**
Going through items one at a time. When a `for` loop goes through each item in a list, each pass through the loop is one iteration.

---

### J

**JSON (JavaScript Object Notation)**
A format for storing and sending data as text. It looks a lot like a Python dictionary. Example: `{"name": "Alice", "age": 25}`. Used everywhere on the web to send data between servers and browsers.

**JSX**
A syntax used in React that looks like HTML but is actually JavaScript. It lets you write what the user interface looks like directly in your JavaScript code. Example: `<h1>Hello</h1>`.

---

### K

**Key**
In a dictionary, the label you use to look up a value. In `{"name": "Alice"}`, `"name"` is the key and `"Alice"` is the value.

**Keyword**
A word that has special meaning in Python and cannot be used as a variable name. Examples: `if`, `else`, `for`, `while`, `def`, `class`, `return`, `import`, `True`, `False`, `None`.

---

### L

**Lambda**
A small anonymous (unnamed) function written in one line. Example: `double = lambda x: x * 2`. Useful for quick, simple operations.

**Library**
A collection of pre-written code that you can use in your programs. Instead of writing everything from scratch, you import a library. Example: the `random` library gives you functions for random numbers.

**List**
An ordered collection of items that can be changed. Created with square brackets. Example: `["apple", "banana", "cherry"]`. Items can be any type and can be added, removed, or changed.

**Local**
A variable that is defined inside a function and can only be used inside that function. The opposite of global.

**Loop**
A way to repeat code multiple times. Python has two kinds: `for` loops (repeat for each item) and `while` loops (repeat while a condition is true).

**LTS (Long Term Support)**
A version of software that will receive updates and bug fixes for a long time. When downloading Node.js, always choose the LTS version for stability.

---

### M

**Method**
A function that belongs to an object. `"hello".upper()` calls the `upper()` method on the string `"hello"`. The difference between a function and a method is that a method is attached to an object.

**Module**
A single Python file that contains code you can import and use in other files. If you have a file called `helpers.py`, it is a module, and you can use it with `import helpers`.

**Mutable**
Something that CAN be changed after it is created. Lists and dictionaries are mutable. You can add, remove, or change their contents.

---

### N

**None**
A special value in Python that means "nothing" or "no value." It is not the same as `0` or `""` (empty string). Functions that do not return anything actually return `None`.

**npm (Node Package Manager)**
A tool that comes with Node.js and lets you install JavaScript libraries (packages). Similar to pip for Python.

---

### O

**Object**
A thing created from a class. It has data (attributes) and actions (methods). Everything in Python is an object -- even numbers and strings.

**OOP (Object-Oriented Programming)**
A way of organizing code using classes and objects. Instead of writing a long list of instructions, you create objects that contain both data and the functions that work on that data.

**Operator**
A symbol that performs an operation. `+` adds, `-` subtracts, `*` multiplies, `==` compares, `and` checks if both things are true. Python has arithmetic, comparison, logical, and assignment operators.

**Output**
Data that a program produces. When you use `print("Hello")`, the text `Hello` appearing on screen is the output.

---

### P

**Package**
A collection of modules organized in a folder. Packages can be installed with pip. Example: `requests` is a package for making HTTP requests.

**Parameter**
A variable in a function definition that receives a value when the function is called. In `def greet(name):`, `name` is the parameter. When you call `greet("Alice")`, the argument `"Alice"` is assigned to the parameter `name`.

**PATH**
A list of folders that your computer searches through when you type a command in the terminal. If Python is not in your PATH, typing `python` will give an error because your computer does not know where to find it.

**Pip**
Python's package installer. A command-line tool that lets you install libraries from the internet. Example: `pip install requests`.

**Polymorphism**
The ability for different classes to be used in the same way. For example, both a `Dog` class and a `Cat` class could have a `speak()` method, but each one does something different. The code that calls `speak()` does not need to know if it is a dog or cat.

**Print**
A built-in function that displays text on the screen. `print("Hello")` shows `Hello` in the terminal. The most basic way to see what your program is doing.

**Promise**
In JavaScript, a Promise represents a value that may not be available yet but will be at some point (or will fail). Used for async operations like fetching data from a server.

**Property**
A way to define a method that is accessed like an attribute (no parentheses needed). Created with the `@property` decorator. Useful for calculated values.

**Props**
In React, data passed from a parent component to a child component. Short for "properties." Like giving instructions to a child component telling it what to display.

**Python**
A programming language known for being easy to read and beginner-friendly. Created by Guido van Rossum in 1991. Named after Monty Python, not the snake.

---

### R

**Recursion**
When a function calls itself. Like looking up a word in a dictionary and the definition uses another word you need to look up, and so on, until you reach a word you understand (the base case).

**Refactoring**
Rewriting code to make it cleaner or more efficient, without changing what it does. Like rewriting a messy essay to make it easier to read -- the content stays the same.

**REPL (Read-Eval-Print Loop)**
An interactive environment where you type Python code and see the result immediately. Open it by typing `python` in your terminal (without a file name). Great for experimenting.

**Repository (Repo)**
A folder that contains a project's code and its entire history of changes, tracked by Git.

**REST API (Representational State Transfer API)**
A common way to build web APIs. Uses standard HTTP methods: GET (read data), POST (create data), PUT (update data), DELETE (remove data). Most web services use REST APIs.

**Return**
A keyword that sends a value back from a function to the code that called it. `return result` gives `result` back. A function stops running when it hits `return`.

**Route**
In a web application, a URL pattern that is connected to a specific function. Example: the route `/about` might show the about page.

---

### S

**Scope**
Where a variable can be seen and used. A variable defined inside a function has "local scope" -- it only exists inside that function. A variable defined outside all functions has "global scope."

**Server**
A computer (or program) that provides data or services to other computers. When you visit a website, your browser (the client) asks a server for the web page.

**Set**
An unordered collection of unique items (no duplicates). Created with curly braces: `{1, 2, 3}`. Useful for removing duplicates and checking membership quickly.

**Slice**
A way to get a portion of a list or string. `my_list[1:4]` gets items at index 1, 2, and 3. Think of slicing a piece of bread from a loaf.

**State**
In React, data that a component keeps track of and that can change over time. When state changes, React automatically updates what is shown on screen. Managed with `useState`.

**Statement**
A complete instruction that Python can execute. `x = 5` is a statement. `if x > 3:` is a statement. Unlike expressions, statements do not produce a value.

**String (str)**
A piece of text. Created with quotes: `"Hello"` or `'Hello'`. Can contain letters, numbers, spaces, symbols -- anything you can type.

**Syntax**
The rules for how code must be written in a programming language. Like grammar rules in English. If your syntax is wrong, Python will give you a SyntaxError.

---

### T

**Terminal**
A text-based way to interact with your computer by typing commands. Also called the command line, command prompt, console, or shell.

**Traceback**
The error message Python shows when something goes wrong. It tells you what the error is and which line of code caused it. Read it from the bottom up -- the last line tells you what went wrong, and the lines above show you where.

**Try/Except**
A way to handle errors without crashing your program. Code in the `try` block is attempted, and if it fails, the `except` block runs instead.

**Tuple**
An ordered collection of items that CANNOT be changed after creation (immutable). Created with parentheses: `(1, 2, 3)`. Like a list, but locked -- you cannot add, remove, or change items.

**Type**
The category of a value. `"hello"` is type `str`, `42` is type `int`, `True` is type `bool`. Use `type(value)` to check.

**Type Hint**
An optional way to indicate what type of data a function expects or returns. Example: `def greet(name: str) -> str:`. Python does not enforce these, but they help you and other programmers understand the code.

---

### U

**URL (Uniform Resource Locator)**
A web address. Example: `https://www.python.org`. Your code can use URLs to fetch data from the internet.

---

### V

**Value**
A piece of data. `42`, `"hello"`, `True`, `[1, 2, 3]` are all values.

**Variable**
A name that stores a value. Like a labeled box -- the label is the variable name, and the thing inside is the value. `age = 25` creates a variable called `age` that holds the number `25`.

**Venv (Virtual Environment)**
A separate, isolated space for a Python project's packages. Each project can have its own venv with its own installed libraries, so they do not interfere with each other. Created with `python -m venv venv`.

---

### W

**Web Scraping**
Automatically extracting data from websites. Your code visits a web page and pulls out the information you want, like product prices or news headlines.

**While Loop**
A loop that repeats code as long as a condition is true. Example: `while count < 10:` keeps running until `count` is no longer less than 10. Be careful -- if the condition never becomes false, the loop runs forever (infinite loop).

---

### X, Y, Z

**Yield**
A keyword used in generator functions. Like `return`, but the function pauses and can be resumed later. Each time you call `next()` on the generator, it runs until the next `yield`.
