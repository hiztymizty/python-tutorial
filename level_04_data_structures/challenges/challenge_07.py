# ============================================
# Level 4 - Challenge 7: Student Grades System
# ============================================
#
# Build a nested data structure that stores student grades
# across multiple subjects. This combines lists, dictionaries,
# and loops into one realistic project.
#
# --- TASK 1: Create the Data Structure ---
# Create a list of dictionaries called "students" where each
# dictionary represents a student with:
#   - "name": student's name (string)
#   - "grades": a dictionary of subject -> score pairs
#
# Use this data:
#   Alice  -> Math: 92, Science: 88, English: 95, History: 78
#   Bob    -> Math: 76, Science: 95, English: 82, History: 90
#   Charlie -> Math: 88, Science: 72, English: 79, History: 85
#   Diana  -> Math: 95, Science: 91, English: 88, History: 92
#
# Print the data structure.
#
# --- TASK 2: Print a Report Card ---
# For EACH student, print their name, all their grades, and
# their average grade.
# Format:
#   --- Alice ---
#   Math: 92
#   Science: 88
#   English: 95
#   History: 78
#   Average: 88.25
#
# Hint: Use sum() and len() on the .values() of the grades dict.
#
# --- TASK 3: Find the Top Student ---
# Calculate each student's average and find who has the highest.
# Print: "Top student: Diana with an average of 91.50"
#
# Hint: You can use max() with a key function, or a loop.
#
# --- TASK 4: Best in Each Subject ---
# For each subject (Math, Science, English, History), find
# which student scored the highest.
# Print:
#   "Best in Math: Diana (95)"
#   "Best in Science: Bob (95)"
#   etc.
#
# --- TASK 5: Class Average per Subject ---
# Calculate the average score across ALL students for each subject.
# Print:
#   "Class average in Math: 87.75"
#   "Class average in Science: 86.50"
#   etc.
#
# Hint: For Task 4 and 5, loop through the subjects, then loop
# through the students inside that loop. Nested loops!
# ============================================

# YOUR CODE HERE (Task 1):



# YOUR CODE HERE (Task 2):



# YOUR CODE HERE (Task 3):



# YOUR CODE HERE (Task 4):



# YOUR CODE HERE (Task 5):



# Expected output example:
# --- Alice ---
#   Math: 92
#   Science: 88
#   English: 95
#   History: 78
#   Average: 88.25
#
# --- Bob ---
#   Math: 76
#   Science: 95
#   English: 82
#   History: 90
#   Average: 85.75
#
# --- Charlie ---
#   Math: 88
#   Science: 72
#   English: 79
#   History: 85
#   Average: 81.00
#
# --- Diana ---
#   Math: 95
#   Science: 91
#   English: 88
#   History: 92
#   Average: 91.50
#
# Top student: Diana with an average of 91.50
#
# Best in Math: Diana (95)
# Best in Science: Bob (95)
# Best in English: Alice (95)
# Best in History: Diana (92)
#
# Class average in Math: 87.75
# Class average in Science: 86.50
# Class average in English: 86.00
# Class average in History: 86.25
