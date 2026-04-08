# ============================================
# Level 7 - Challenge 4: Add Error Handling to a Calculator
# ============================================
# MISSION: Take a basic calculator function and make it bulletproof
#          with proper error handling.
#
# Instructions:
# 1. The calculator function below has NO error handling
# 2. Add try/except to handle:
#    - Invalid numbers (ValueError)
#    - Division by zero (ZeroDivisionError)
#    - Invalid operator (custom handling)
# 3. Add input validation
# 4. Make it loop until the user types "quit"
# ============================================

# --- ORIGINAL (BROKEN) CALCULATOR ---
# This crashes on bad input!

def broken_calculator():
    """A calculator with NO error handling — will crash easily!"""
    num1 = float(input("First number: "))
    operator = input("Operator (+, -, *, /): ")
    num2 = float(input("Second number: "))

    if operator == "+":
        print(f"Result: {num1 + num2}")
    elif operator == "-":
        print(f"Result: {num1 - num2}")
    elif operator == "*":
        print(f"Result: {num1 * num2}")
    elif operator == "/":
        print(f"Result: {num1 / num2}")

# Don't run the broken one! It's just for reference.


# ============================================
# YOUR CODE HERE — Fix the calculator!
# ============================================

# Hint 1: Wrap input conversion in try/except ValueError
# Hint 2: Check for division by zero before dividing
# Hint 3: Handle invalid operators with a clear message
# Hint 4: Use a while loop with "quit" to exit

# --- SOLUTION (try yourself first!) ---
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#

def safe_calculator():
    """A bulletproof calculator with full error handling."""
    print("=" * 50)
    print("SAFE CALCULATOR")
    print("Type 'quit' to exit")
    print("=" * 50)

    valid_operators = {"+", "-", "*", "/", "**", "//", "%"}

    while True:
        print()
        # Get first number
        num1_str = input("First number (or 'quit'): ").strip()
        if num1_str.lower() == "quit":
            print("Goodbye!")
            break

        try:
            num1 = float(num1_str)
        except ValueError:
            print(f"  Error: '{num1_str}' is not a valid number. Try again.")
            continue

        # Get operator
        operator = input("Operator (+, -, *, /, **, //, %): ").strip()
        if operator not in valid_operators:
            print(f"  Error: '{operator}' is not a valid operator.")
            print(f"  Valid operators: {', '.join(sorted(valid_operators))}")
            continue

        # Get second number
        num2_str = input("Second number: ").strip()
        try:
            num2 = float(num2_str)
        except ValueError:
            print(f"  Error: '{num2_str}' is not a valid number. Try again.")
            continue

        # Perform calculation
        try:
            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                result = num1 / num2
            elif operator == "**":
                result = num1 ** num2
            elif operator == "//":
                result = num1 // num2
            elif operator == "%":
                result = num1 % num2
            else:
                print("  Error: Unknown operator.")
                continue

            # Display result nicely
            # Show as integer if the result is a whole number
            if result == int(result):
                print(f"  Result: {num1} {operator} {num2} = {int(result)}")
            else:
                print(f"  Result: {num1} {operator} {num2} = {result:.6g}")

        except ZeroDivisionError:
            print("  Error: Cannot divide by zero!")
        except OverflowError:
            print("  Error: Result is too large to calculate!")
        except Exception as e:
            print(f"  Unexpected error: {e}")


# Run the safe calculator
safe_calculator()
