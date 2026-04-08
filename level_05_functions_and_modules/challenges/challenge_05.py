# ============================================
# Level 5 - Challenge 5: *args for Statistics
# ============================================
# Objective: Create a function that accepts any number of numbers
# and returns useful statistics about them.
# ============================================


# --- TASK 1: Basic stats function ---
# Write a function "get_stats" that accepts *args (any number of
# numbers) and returns a dictionary with:
#   - count: how many numbers
#   - total: sum of all numbers
#   - average: mean value
#   - minimum: smallest number
#   - maximum: largest number
#
# Handle the case where no numbers are given (return a dict with
# all zeros or a message).

# Your code here:
# def get_stats(*numbers):
#     ...


# --- TASK 2: Extended stats ---
# Write a function "get_extended_stats" that includes everything
# from Task 1 plus:
#   - range: max - min
#   - median: the middle value (sort first!)
#   - is_sorted: True if numbers were given in ascending order

# Your code here:


# --- TASK 3: Grade analyzer ---
# Write a function "analyze_grades" that accepts *args of grades
# (0-100) and returns a dictionary with:
#   - average: the average grade
#   - highest: the highest grade
#   - lowest: the lowest grade
#   - passing: how many grades are >= 60
#   - failing: how many grades are < 60
#   - letter_grade: the letter grade of the average
#     (A: 90+, B: 80+, C: 70+, D: 60+, F: below 60)

# Your code here:


# --- TASK 4: Test your functions ---
# Test with: 85, 92, 78, 95, 88, 72, 91, 83, 87, 79
# Test with: a single number
# Test with: no numbers

# Your code here:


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

print("=== Challenge 5 Solutions ===\n")

# TASK 1:
def get_stats(*numbers):
    if not numbers:
        return {"count": 0, "total": 0, "average": 0, "minimum": 0, "maximum": 0}

    return {
        "count": len(numbers),
        "total": sum(numbers),
        "average": sum(numbers) / len(numbers),
        "minimum": min(numbers),
        "maximum": max(numbers),
    }

# TASK 2:
def get_extended_stats(*numbers):
    if not numbers:
        return {"error": "No numbers provided"}

    sorted_nums = sorted(numbers)
    n = len(numbers)

    # Calculate median
    if n % 2 == 0:
        median = (sorted_nums[n // 2 - 1] + sorted_nums[n // 2]) / 2
    else:
        median = sorted_nums[n // 2]

    return {
        "count": n,
        "total": sum(numbers),
        "average": round(sum(numbers) / n, 2),
        "minimum": min(numbers),
        "maximum": max(numbers),
        "range": max(numbers) - min(numbers),
        "median": median,
        "is_sorted": list(numbers) == sorted_nums,
    }

# TASK 3:
def analyze_grades(*grades):
    if not grades:
        return {"error": "No grades provided"}

    average = sum(grades) / len(grades)

    # Determine letter grade
    if average >= 90:
        letter = "A"
    elif average >= 80:
        letter = "B"
    elif average >= 70:
        letter = "C"
    elif average >= 60:
        letter = "D"
    else:
        letter = "F"

    return {
        "average": round(average, 1),
        "highest": max(grades),
        "lowest": min(grades),
        "passing": sum(1 for g in grades if g >= 60),
        "failing": sum(1 for g in grades if g < 60),
        "letter_grade": letter,
    }

# TASK 4: Testing
print("--- Task 1: Basic stats ---")
stats = get_stats(85, 92, 78, 95, 88, 72, 91, 83, 87, 79)
for key, value in stats.items():
    print(f"  {key}: {value}")

print("\n--- Single number ---")
stats_one = get_stats(42)
for key, value in stats_one.items():
    print(f"  {key}: {value}")

print("\n--- No numbers ---")
stats_none = get_stats()
for key, value in stats_none.items():
    print(f"  {key}: {value}")

print("\n--- Task 2: Extended stats ---")
ext_stats = get_extended_stats(85, 92, 78, 95, 88, 72, 91, 83, 87, 79)
for key, value in ext_stats.items():
    print(f"  {key}: {value}")

print("\n--- Extended stats (sorted input) ---")
ext_sorted = get_extended_stats(1, 2, 3, 4, 5)
for key, value in ext_sorted.items():
    print(f"  {key}: {value}")

print("\n--- Task 3: Grade analyzer ---")
grades_result = analyze_grades(85, 92, 78, 95, 88, 72, 91, 83, 87, 79)
for key, value in grades_result.items():
    print(f"  {key}: {value}")

print("\n--- Grade analyzer (with failing grades) ---")
grades_mixed = analyze_grades(95, 42, 88, 55, 73, 38, 91, 60)
for key, value in grades_mixed.items():
    print(f"  {key}: {value}")
