# ============================================
# Level 5 - Challenge 4: Return Values (Temperature Converter)
# ============================================
# Objective: Write functions that return values. Build a complete
# temperature conversion toolkit.
# ============================================


# --- TASK 1: Celsius to Fahrenheit ---
# Write a function that takes Celsius and RETURNS Fahrenheit.
# Formula: F = C * 9/5 + 32

# Your code here:


# --- TASK 2: Fahrenheit to Celsius ---
# Write a function that takes Fahrenheit and RETURNS Celsius.
# Formula: C = (F - 32) * 5/9

# Your code here:


# --- TASK 3: Celsius to Kelvin ---
# Write a function that takes Celsius and RETURNS Kelvin.
# Formula: K = C + 273.15

# Your code here:


# --- TASK 4: Any-to-any converter ---
# Write a function "convert_temp" that takes:
#   temp (float) -- the temperature value
#   from_unit (str) -- "C", "F", or "K"
#   to_unit (str) -- "C", "F", or "K"
# Returns the converted temperature.
#
# Hint: Convert everything to Celsius first, then to the target unit.

# Your code here:


# --- TASK 5: Temperature report ---
# Write a function "temp_report" that takes a Celsius temperature
# and RETURNS a dictionary with all three conversions:
#   {"celsius": 100, "fahrenheit": 212.0, "kelvin": 373.15}

# Your code here:


# --- TASK 6: Batch converter ---
# Write a function "batch_convert" that takes a LIST of temperatures
# and a from/to unit, and RETURNS a list of converted temperatures.
# Example: batch_convert([0, 20, 100], "C", "F") -> [32.0, 68.0, 212.0]

# Your code here:


# --- TASK 7: Use your functions ---
# Convert and print:
# a) Body temperature (37C) to F and K
# b) A hot day (100F) to C and K
# c) Absolute zero (0K) to C and F
# d) A batch of [0, 25, 50, 75, 100] from C to F


# ============================================
# SOLUTIONS
# ============================================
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

# --- SOLUTIONS ---

print("=== Challenge 4 Solutions ===\n")

# TASK 1:
def celsius_to_fahrenheit(celsius):
    return celsius * 9/5 + 32

# TASK 2:
def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

# TASK 3:
def celsius_to_kelvin(celsius):
    return celsius + 273.15

# Helper: Kelvin to Celsius (needed for task 4)
def kelvin_to_celsius(kelvin):
    return kelvin - 273.15

# TASK 4:
def convert_temp(temp, from_unit, to_unit):
    # First, convert to Celsius
    if from_unit == "C":
        celsius = temp
    elif from_unit == "F":
        celsius = fahrenheit_to_celsius(temp)
    elif from_unit == "K":
        celsius = kelvin_to_celsius(temp)
    else:
        return f"Unknown unit: {from_unit}"

    # Then, convert from Celsius to target
    if to_unit == "C":
        return celsius
    elif to_unit == "F":
        return celsius_to_fahrenheit(celsius)
    elif to_unit == "K":
        return celsius_to_kelvin(celsius)
    else:
        return f"Unknown unit: {to_unit}"

# TASK 5:
def temp_report(celsius):
    return {
        "celsius": celsius,
        "fahrenheit": celsius_to_fahrenheit(celsius),
        "kelvin": celsius_to_kelvin(celsius),
    }

# TASK 6:
def batch_convert(temps, from_unit, to_unit):
    return [round(convert_temp(t, from_unit, to_unit), 2) for t in temps]

# TASK 7: Testing
print("--- Task 7a: Body temperature (37C) ---")
print(f"  37C = {celsius_to_fahrenheit(37):.1f}F")
print(f"  37C = {celsius_to_kelvin(37):.2f}K")

print("\n--- Task 7b: Hot day (100F) ---")
print(f"  100F = {convert_temp(100, 'F', 'C'):.1f}C")
print(f"  100F = {convert_temp(100, 'F', 'K'):.2f}K")

print("\n--- Task 7c: Absolute zero (0K) ---")
print(f"  0K = {convert_temp(0, 'K', 'C'):.2f}C")
print(f"  0K = {convert_temp(0, 'K', 'F'):.2f}F")

print("\n--- Task 7d: Batch convert C to F ---")
temps_c = [0, 25, 50, 75, 100]
temps_f = batch_convert(temps_c, "C", "F")
for c, f in zip(temps_c, temps_f):
    print(f"  {c}C = {f}F")

print("\n--- Bonus: Full report for 37C ---")
report = temp_report(37)
for unit, value in report.items():
    print(f"  {unit}: {value:.2f}")
