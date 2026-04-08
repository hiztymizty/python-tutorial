# Level 2 Capstone Project: Personal Calculator

## Overview

Congratulations on completing all eight lessons in Level 2! Now it is time to combine everything you learned into a real, useful program.

You will build a **personal calculator** that takes two numbers and an operation from the user, performs the calculation, and displays a nicely formatted result. This project uses every concept from Level 2:

- Variables to store user inputs and results
- Strings and string formatting (f-strings)
- Numbers (integers and floats)
- Booleans (for controlling program flow)
- Type conversion (`input()` returns strings, so you must convert to numbers)
- User input with `input()`
- Good variable naming conventions

---

## Requirements

Your program (`main.py`) must include:

1. **Greet the user** with a welcome message and a decorative header
2. **Ask for two numbers** using `input()` and convert them to floats
3. **Ask for an operation** (`+`, `-`, `*`, `/`)
4. **Perform the calculation** based on the chosen operation
5. **Display the result** using f-strings with proper formatting (2 decimal places)
6. **Handle division by zero** -- if the user tries to divide by zero, print a friendly error message instead of crashing
7. **Allow multiple calculations** -- after each result, ask "Do you want to calculate again?" and keep going until the user says no
8. **Display a goodbye message** when the user is done

---

## How to Complete This Project

1. Open `main.py` in this folder
2. Read the starter code and comments
3. Fill in the missing logic where indicated
4. Run the program and test with different inputs
5. Make sure division by zero does not crash your program

---

## Example Output

```
==========================================
       PERSONAL CALCULATOR
==========================================

Enter your first number: 15
Enter your second number: 4

Choose an operation:
  + (addition)
  - (subtraction)
  * (multiplication)
  / (division)

Your choice: *

  15.00 * 4.00 = 60.00

Would you like to calculate again? (yes/no): yes

Enter your first number: 10
Enter your second number: 0

Choose an operation:
  + (addition)
  - (subtraction)
  * (multiplication)
  / (division)

Your choice: /

  Error: Cannot divide by zero!

Would you like to calculate again? (yes/no): no

Thanks for using the Personal Calculator! Goodbye!
==========================================
```

---

## Stretch Goals (Optional)

- Add support for exponentiation (`**`) and modulo (`%`)
- Keep a running count of how many calculations were performed
- Show a summary of all calculations when the user quits
- Add input validation (what if the user types "abc" instead of a number?)

---

Good luck, and have fun building your first useful tool!
