# ============================================
# Level 7 - Challenge 6: Rewrite Loops as List Comprehensions
# ============================================
# MISSION: Convert each regular loop into a list comprehension.
#          Then verify both produce the same result.
#
# Instructions:
# For each exercise, replace the regular loop with a list comprehension.
# ============================================


# ============================================
# Exercise 1: Square all numbers
# ============================================
print("Exercise 1: Square numbers")

# Regular loop:
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares_loop = []
for n in numbers:
    squares_loop.append(n ** 2)

# YOUR COMPREHENSION HERE:
squares_comp = [n ** 2 for n in numbers]

print(f"  Loop:          {squares_loop}")
print(f"  Comprehension: {squares_comp}")
print(f"  Match: {squares_loop == squares_comp}")


# ============================================
# Exercise 2: Filter even numbers
# ============================================
print("\nExercise 2: Even numbers only")

numbers = list(range(1, 21))
evens_loop = []
for n in numbers:
    if n % 2 == 0:
        evens_loop.append(n)

# YOUR COMPREHENSION HERE:
evens_comp = [n for n in numbers if n % 2 == 0]

print(f"  Loop:          {evens_loop}")
print(f"  Comprehension: {evens_comp}")
print(f"  Match: {evens_loop == evens_comp}")


# ============================================
# Exercise 3: Uppercase words longer than 3 letters
# ============================================
print("\nExercise 3: Uppercase long words")

words = ["the", "quick", "brown", "fox", "jumps", "over", "the", "lazy", "dog"]
long_upper_loop = []
for word in words:
    if len(word) > 3:
        long_upper_loop.append(word.upper())

# YOUR COMPREHENSION HERE:
long_upper_comp = [word.upper() for word in words if len(word) > 3]

print(f"  Loop:          {long_upper_loop}")
print(f"  Comprehension: {long_upper_comp}")
print(f"  Match: {long_upper_loop == long_upper_comp}")


# ============================================
# Exercise 4: Flatten a nested list
# ============================================
print("\nExercise 4: Flatten nested list")

nested = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
flat_loop = []
for sublist in nested:
    for item in sublist:
        flat_loop.append(item)

# YOUR COMPREHENSION HERE:
flat_comp = [item for sublist in nested for item in sublist]

print(f"  Loop:          {flat_loop}")
print(f"  Comprehension: {flat_comp}")
print(f"  Match: {flat_loop == flat_comp}")


# ============================================
# Exercise 5: Label as pass/fail
# ============================================
print("\nExercise 5: Pass/Fail labels")

scores = [92, 45, 78, 33, 85, 61, 55, 99]
labels_loop = []
for score in scores:
    if score >= 60:
        labels_loop.append("Pass")
    else:
        labels_loop.append("Fail")

# YOUR COMPREHENSION HERE:
labels_comp = ["Pass" if score >= 60 else "Fail" for score in scores]

print(f"  Loop:          {labels_loop}")
print(f"  Comprehension: {labels_comp}")
print(f"  Match: {labels_loop == labels_comp}")


# ============================================
# Exercise 6: Extract first letters
# ============================================
print("\nExercise 6: First letters of names starting with vowels")

names = ["Alice", "Bob", "Eve", "Oscar", "Ursula", "Ivy", "John"]
vowel_firsts_loop = []
for name in names:
    if name[0].lower() in "aeiou":
        vowel_firsts_loop.append(name[0])

# YOUR COMPREHENSION HERE:
vowel_firsts_comp = [name[0] for name in names if name[0].lower() in "aeiou"]

print(f"  Loop:          {vowel_firsts_loop}")
print(f"  Comprehension: {vowel_firsts_comp}")
print(f"  Match: {vowel_firsts_loop == vowel_firsts_comp}")


# ============================================
# Exercise 7: Celsius to Fahrenheit (filtered)
# ============================================
print("\nExercise 7: Warm Celsius to Fahrenheit")

celsius_temps = [-10, 0, 15, 22, 30, -5, 37, 100]
warm_f_loop = []
for c in celsius_temps:
    if c > 0:
        warm_f_loop.append(round(c * 9/5 + 32, 1))

# YOUR COMPREHENSION HERE:
warm_f_comp = [round(c * 9/5 + 32, 1) for c in celsius_temps if c > 0]

print(f"  Loop:          {warm_f_loop}")
print(f"  Comprehension: {warm_f_comp}")
print(f"  Match: {warm_f_loop == warm_f_comp}")


# ============================================
# SUMMARY
# ============================================
print("\n" + "=" * 50)
print("All exercises complete!")
print("Pattern: [EXPRESSION for ITEM in ITERABLE if CONDITION]")
print("=" * 50)
