# ============================================
# Level 4 - Challenge 8: List Combiner
# ============================================
#
# Practice using zip() and enumerate() to combine and
# process multiple lists together. These are two of the
# most useful tools in Python!
#
# --- TASK 1: Pair Up with zip() ---
# You have three lists:
#   products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headset"]
#   prices = [999.99, 29.99, 79.99, 349.99, 59.99]
#   quantities = [5, 50, 30, 10, 25]
#
# Use zip() to print each product with its price and quantity:
#   "Laptop: $999.99 (5 in stock)"
#   "Mouse: $29.99 (50 in stock)"
#   etc.
#
# --- TASK 2: Create a List of Dictionaries ---
# Using the same three lists and zip(), create a list of
# dictionaries called "inventory" where each dict has keys:
# "product", "price", "quantity"
#
# Print the inventory list.
#
# Hint: Use a for loop with zip, or a list comprehension if
# you're feeling adventurous!
#
# --- TASK 3: Numbered Inventory Report ---
# Use enumerate() with your inventory list to print a
# numbered report:
#   "1. Laptop - $999.99 x 5 = $4999.95"
#   "2. Mouse - $29.99 x 50 = $1499.50"
#   etc.
#
# Also calculate and print the grand total value of all items.
#
# --- TASK 4: Combine zip and enumerate ---
# You have two lists of runners and their finish times:
#   runners = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
#   times = [12.5, 11.8, 13.2, 11.5, 12.1]
#
# First, pair them with zip(). Then sort the pairs by time
# (fastest first). Then use enumerate(start=1) to print
# the final standings:
#   "1st place: Diana (11.5 seconds)"
#   "2nd place: Bob (11.8 seconds)"
#   etc.
#
# Hint: Use sorted() with a key parameter on the zipped pairs!
#
# --- TASK 5: Unzip ---
# "Unzipping" is the reverse of zipping.
# Given a list of tuples:
#   paired = [("Alice", 90), ("Bob", 85), ("Charlie", 92)]
#
# "Unzip" it into two separate lists: names and scores.
# Hint: Use zip(*paired) -- the * unpacks the list!
# Print both separate lists.
#
# --- BONUS: Parallel Processing ---
# You have monthly sales for two years:
#   year_2024 = [100, 120, 115, 130, 145, 160, 155, 170, 180, 165, 190, 200]
#   year_2025 = [110, 125, 130, 140, 155, 170, 165, 185, 195, 175, 205, 220]
#   months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
#             "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
#
# Use zip() to compare each month. Print whether sales went
# up, down, or stayed the same, and by how much.
# ============================================

# YOUR CODE HERE (Task 1):



# YOUR CODE HERE (Task 2):



# YOUR CODE HERE (Task 3):



# YOUR CODE HERE (Task 4):



# YOUR CODE HERE (Task 5):



# YOUR CODE HERE (Bonus):



# Expected output example:
# --- Product List ---
# Laptop: $999.99 (5 in stock)
# Mouse: $29.99 (50 in stock)
# Keyboard: $79.99 (30 in stock)
# Monitor: $349.99 (10 in stock)
# Headset: $59.99 (25 in stock)
#
# --- Inventory (list of dicts) ---
# [{'product': 'Laptop', 'price': 999.99, 'quantity': 5}, ...]
#
# --- Numbered Inventory Report ---
# 1. Laptop - $999.99 x 5 = $4999.95
# 2. Mouse - $29.99 x 50 = $1499.50
# 3. Keyboard - $79.99 x 30 = $2399.70
# 4. Monitor - $349.99 x 10 = $3499.90
# 5. Headset - $59.99 x 25 = $1499.75
# Grand total: $13898.80
#
# --- Race Results ---
# 1st place: Diana (11.5 seconds)
# 2nd place: Bob (11.8 seconds)
# 3rd place: Eve (12.1 seconds)
# 4th place: Alice (12.5 seconds)
# 5th place: Charlie (13.2 seconds)
#
# --- Unzipped ---
# Names: ['Alice', 'Bob', 'Charlie']
# Scores: [90, 85, 92]
#
# --- Monthly Comparison ---
# Jan: 100 -> 110 (UP by 10)
# Feb: 120 -> 125 (UP by 5)
# ...
