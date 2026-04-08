# ============================================
# Level 2 Capstone: Personal Calculator
# ============================================
# This program is a simple calculator that:
#   - Asks the user for two numbers
#   - Asks which operation to perform (+, -, *, /)
#   - Displays the formatted result
#   - Handles division by zero
#   - Lets the user calculate again and again
#
# Concepts used:
#   - Variables, strings, numbers, booleans
#   - Type conversion (str -> float)
#   - User input with input()
#   - f-string formatting
#   - Good naming conventions
# ============================================


# --- WELCOME MESSAGE ---
# Print a decorative header so the user knows what program they're using
print("=" * 45)
print("         PERSONAL CALCULATOR")
print("=" * 45)

# This variable controls whether we keep calculating
keep_going = True

# Track how many calculations we perform
calculation_count = 0

# --- MAIN CALCULATION LOOP ---
while keep_going:
    print()

    # --- Step 1: Get the first number from the user ---
    # input() always returns a string, so we convert to float
    first_input = input("Enter your first number: ")
    first_number = float(first_input)

    # --- Step 2: Get the second number from the user ---
    second_input = input("Enter your second number: ")
    second_number = float(second_input)

    # --- Step 3: Show the operation menu ---
    print()
    print("Choose an operation:")
    print("  + (addition)")
    print("  - (subtraction)")
    print("  * (multiplication)")
    print("  / (division)")
    print()
    operation = input("Your choice: ")

    # --- Step 4: Perform the calculation ---
    # We use a variable to track whether we got a valid result
    has_error = False
    result = 0.0

    if operation == "+":
        result = first_number + second_number
    elif operation == "-":
        result = first_number - second_number
    elif operation == "*":
        result = first_number * second_number
    elif operation == "/":
        # Division by zero check!
        # Dividing by zero is mathematically undefined and would crash our program
        if second_number == 0:
            has_error = True
        else:
            result = first_number / second_number
    else:
        # The user typed something we don't recognize
        print(f"\n  Error: '{operation}' is not a valid operation!")
        has_error = True

    # --- Step 5: Display the result ---
    print()
    if has_error and operation == "/":
        # Special message for division by zero
        print("  Error: Cannot divide by zero!")
    elif has_error:
        # The error message was already printed above for invalid operations
        pass
    else:
        # Show the calculation with nice formatting
        # :.2f means "show 2 decimal places"
        print(f"  {first_number:.2f} {operation} {second_number:.2f} = {result:.2f}")
        calculation_count += 1

    # --- Step 6: Ask if they want to continue ---
    print()
    again = input("Would you like to calculate again? (yes/no): ")

    # Convert to lowercase so "Yes", "YES", "yes" all work
    again_lower = again.lower()

    # If they type anything other than "yes" or "y", we stop
    if again_lower != "yes" and again_lower != "y":
        keep_going = False

# --- GOODBYE MESSAGE ---
print()
if calculation_count == 1:
    print(f"You performed {calculation_count} calculation. Nice!")
elif calculation_count > 1:
    print(f"You performed {calculation_count} calculations. Great work!")
else:
    print("No calculations completed. Maybe next time!")

print("Thanks for using the Personal Calculator! Goodbye!")
print("=" * 45)
