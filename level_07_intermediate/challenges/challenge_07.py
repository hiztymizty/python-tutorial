# ============================================
# Level 7 - Challenge 7: Dict Comprehension from Two Lists
# ============================================
# MISSION: Use dictionary comprehensions to combine, transform,
#          and filter data from lists into dictionaries.
#
# Instructions:
# Complete each exercise using a dictionary comprehension.
# ============================================


# ============================================
# Exercise 1: Zip two lists into a dictionary
# ============================================
print("Exercise 1: Country -> Capital")

countries = ["France", "Japan", "Brazil", "Egypt", "Australia"]
capitals = ["Paris", "Tokyo", "Brasilia", "Cairo", "Canberra"]

# YOUR COMPREHENSION HERE:
country_capitals = {country: capital for country, capital in zip(countries, capitals)}

print(f"  {country_capitals}")
# {'France': 'Paris', 'Japan': 'Tokyo', ...}


# ============================================
# Exercise 2: Reverse the dictionary
# ============================================
print("\nExercise 2: Capital -> Country (reversed)")

# YOUR COMPREHENSION HERE:
capital_countries = {capital: country for country, capital in country_capitals.items()}

print(f"  {capital_countries}")
# {'Paris': 'France', 'Tokyo': 'Japan', ...}


# ============================================
# Exercise 3: Word lengths (only long words)
# ============================================
print("\nExercise 3: Long word lengths")

words = ["hi", "python", "is", "absolutely", "fantastic", "go", "programming"]

# YOUR COMPREHENSION HERE (only words with 5+ characters):
long_word_lengths = {word: len(word) for word in words if len(word) >= 5}

print(f"  {long_word_lengths}")
# {'python': 6, 'absolutely': 10, 'fantastic': 9, 'programming': 11}


# ============================================
# Exercise 4: Student grades with letter grades
# ============================================
print("\nExercise 4: Number grades to letter grades")

students = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
scores = [92, 85, 67, 95, 78]

def to_letter(score):
    if score >= 90: return "A"
    if score >= 80: return "B"
    if score >= 70: return "C"
    if score >= 60: return "D"
    return "F"

# YOUR COMPREHENSION HERE:
student_letters = {name: to_letter(score) for name, score in zip(students, scores)}

print(f"  {student_letters}")
# {'Alice': 'A', 'Bob': 'B', 'Charlie': 'D', 'Diana': 'A', 'Eve': 'C'}


# ============================================
# Exercise 5: Indexed dictionary
# ============================================
print("\nExercise 5: Index -> fruit mapping")

fruits = ["apple", "banana", "cherry", "date", "elderberry"]

# YOUR COMPREHENSION HERE (index: fruit):
indexed = {i: fruit for i, fruit in enumerate(fruits)}

print(f"  {indexed}")
# {0: 'apple', 1: 'banana', ...}


# ============================================
# Exercise 6: Filter a dictionary
# ============================================
print("\nExercise 6: Expensive items only")

prices = {
    "notebook": 2.50,
    "laptop": 999.99,
    "pen": 1.25,
    "phone": 699.99,
    "eraser": 0.50,
    "tablet": 449.99,
}

# YOUR COMPREHENSION HERE (items over $10):
expensive = {item: price for item, price in prices.items() if price > 10}

print(f"  {expensive}")
# {'laptop': 999.99, 'phone': 699.99, 'tablet': 449.99}


# ============================================
# Exercise 7: Squash duplicate values
# ============================================
print("\nExercise 7: Group items by first letter")

animals = ["ant", "bear", "cat", "antelope", "crow", "buffalo", "ape"]

# This one uses a regular loop (grouping is complex for comprehensions):
grouped = {}
for animal in animals:
    letter = animal[0]
    if letter not in grouped:
        grouped[letter] = []
    grouped[letter].append(animal)

print(f"  {grouped}")
# {'a': ['ant', 'antelope', 'ape'], 'b': ['bear', 'buffalo'], 'c': ['cat', 'crow']}

# But we CAN use a comprehension to count per group:
letter_counts = {letter: len(animals_list) for letter, animals_list in grouped.items()}
print(f"  Counts: {letter_counts}")


# ============================================
# SUMMARY
# ============================================
print("\n" + "=" * 50)
print("All exercises complete!")
print("Pattern: {key: value for item in iterable if condition}")
print("=" * 50)
