# ============================================
# Level 3 - Challenge 4: Menu System
# ============================================
#
# --- TASK: Build a Simple Menu with Nested Conditions ---
# Create a restaurant ordering system:
#
# Main Menu:
#   1. Food
#   2. Drinks
#   3. Desserts
#
# If the user picks "1" (Food), show a sub-menu:
#   1a. Burger - $8.99
#   1b. Pizza - $10.99
#   1c. Salad - $7.49
#
# If the user picks "2" (Drinks), show a sub-menu:
#   2a. Coffee - $3.99
#   2b. Soda - $1.99
#   2c. Water - $0.99
#
# If the user picks "3" (Desserts), show a sub-menu:
#   3a. Ice Cream - $4.99
#   3b. Cake - $5.49
#   3c. Cookie - $2.49
#
# Any other choice -> "Invalid selection"
#
# Use nested if/elif/else (an if inside another if).
# Display the item name and price with f-string formatting.
#
# Hint: Set the category variable first, then set the item
#       variable. Use one if/elif/else for the category
#       and another INSIDE for the item.
# ============================================

# YOUR CODE HERE:
# Set these variables to test different combinations
# main_choice = "1"
# sub_choice = "b"



# Expected output example (main_choice="1", sub_choice="b"):
# Category: Food
# You ordered: Pizza
# Price: $10.99

# Expected output example (main_choice="2", sub_choice="a"):
# Category: Drinks
# You ordered: Coffee
# Price: $3.99

# Expected output example (main_choice="4"):
# Invalid category selection!


# ============================================
# --- BONUS: Order summary ---
# After selecting an item, ask for a quantity.
# Calculate and display the total with tax (8%).
#
# Hint: total = price * quantity
#       tax = total * 0.08
#       grand_total = total + tax
# ============================================

# YOUR CODE HERE (Bonus):



# Expected output example:
# You ordered: 2x Pizza
# Subtotal: $21.98
# Tax (8%): $1.76
# Total: $23.74
