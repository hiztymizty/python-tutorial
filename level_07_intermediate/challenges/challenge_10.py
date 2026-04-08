# ============================================
# Level 7 - Challenge 10: Use map/filter to Transform Data
# ============================================
# MISSION: Use map() and filter() to process a dataset of people.
#
# Instructions:
# 1. Given a list of people (dicts with name, age, city, salary):
# 2. Use filter() to find people over 25
# 3. Use map() to create formatted strings
# 4. Use filter() + map() to find high earners and format them
# 5. Use reduce() to calculate total salary
# 6. Compare each solution with a list comprehension equivalent
# ============================================

from functools import reduce

# --- THE DATA ---
people = [
    {"name": "Alice", "age": 30, "city": "New York", "salary": 75000},
    {"name": "Bob", "age": 22, "city": "Chicago", "salary": 45000},
    {"name": "Charlie", "age": 35, "city": "Boston", "salary": 92000},
    {"name": "Diana", "age": 28, "city": "Seattle", "salary": 68000},
    {"name": "Eve", "age": 24, "city": "Austin", "salary": 52000},
    {"name": "Frank", "age": 40, "city": "Denver", "salary": 105000},
    {"name": "Grace", "age": 26, "city": "Portland", "salary": 61000},
    {"name": "Hank", "age": 33, "city": "Miami", "salary": 88000},
]


# ============================================
# YOUR CODE HERE
# ============================================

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

print("=" * 50)
print("Processing People Data")
print("=" * 50)

# --- Task 1: Filter people over 25 ---
print("\n--- Task 1: People over 25 ---")

# Using filter:
over_25_filter = list(filter(lambda p: p["age"] > 25, people))
# Using comprehension:
over_25_comp = [p for p in people if p["age"] > 25]

print("  filter():")
for p in over_25_filter:
    print(f"    {p['name']}, age {p['age']}")
print(f"  Same result? {over_25_filter == over_25_comp}")


# --- Task 2: Get just the names (using map) ---
print("\n--- Task 2: Extract names ---")

# Using map:
names_map = list(map(lambda p: p["name"], people))
# Using comprehension:
names_comp = [p["name"] for p in people]

print(f"  map():          {names_map}")
print(f"  comprehension:  {names_comp}")
print(f"  Same? {names_map == names_comp}")


# --- Task 3: Format as "Name (age) - City" ---
print("\n--- Task 3: Formatted strings ---")

# Using map:
formatted_map = list(map(
    lambda p: f"{p['name']} ({p['age']}) - {p['city']}",
    people
))
# Using comprehension:
formatted_comp = [f"{p['name']} ({p['age']}) - {p['city']}" for p in people]

print("  map():")
for line in formatted_map:
    print(f"    {line}")
print(f"  Same? {formatted_map == formatted_comp}")


# --- Task 4: High earners (salary > $70k), show name and salary ---
print("\n--- Task 4: High earners (>$70k) ---")

# Using filter + map:
high_earners = list(map(
    lambda p: f"{p['name']}: ${p['salary']:,}",
    filter(lambda p: p["salary"] > 70000, people)
))
# Using comprehension:
high_earners_comp = [
    f"{p['name']}: ${p['salary']:,}"
    for p in people
    if p["salary"] > 70000
]

print("  filter + map:")
for line in high_earners:
    print(f"    {line}")
print(f"  Same? {high_earners == high_earners_comp}")


# --- Task 5: Total salary using reduce ---
print("\n--- Task 5: Total and average salary ---")

total_salary = reduce(lambda acc, p: acc + p["salary"], people, 0)
avg_salary = total_salary / len(people)

# Comprehension equivalent for sum:
total_comp = sum(p["salary"] for p in people)

print(f"  Total salary (reduce): ${total_salary:,}")
print(f"  Total salary (sum):    ${total_comp:,}")
print(f"  Average salary:        ${avg_salary:,.2f}")
print(f"  Same? {total_salary == total_comp}")


# --- Task 6: Age groups ---
print("\n--- Task 6: Categorize by age ---")

categorized = list(map(
    lambda p: {
        **p,
        "group": "Senior" if p["age"] >= 35 else "Mid" if p["age"] >= 28 else "Junior"
    },
    people
))

for p in categorized:
    print(f"    {p['name']:10s} age {p['age']:2d} -> {p['group']}")


# --- Task 7: Salary adjustments ---
print("\n--- Task 7: 10% raise for underpaid employees ---")

adjusted = list(map(
    lambda p: {**p, "salary": round(p["salary"] * 1.10)} if p["salary"] < 70000 else p,
    people
))

for original, adjusted_p in zip(people, adjusted):
    if original["salary"] != adjusted_p["salary"]:
        print(f"    {adjusted_p['name']}: ${original['salary']:,} -> ${adjusted_p['salary']:,} (+10%)")
    else:
        print(f"    {adjusted_p['name']}: ${original['salary']:,} (no change)")


print("\n" + "=" * 50)
print("Challenge complete!")
print("=" * 50)
