# ============================================
# Level 3 - Challenge 2: Ticket Pricing System
# ============================================
#
# --- TASK: Build a Ticket Pricing System ---
# A movie theater charges different prices based on age:
#
#   Age 0-4    -> Free (no charge)
#   Age 5-12   -> Child ticket: $6.00
#   Age 13-17  -> Teen ticket: $9.00
#   Age 18-64  -> Adult ticket: $12.00
#   Age 65+    -> Senior ticket: $8.00
#
# Create a variable called 'age' and use if/elif/else
# to determine the correct ticket type and price.
# Print the result using f-strings with 2 decimal places.
#
# Then test your code by changing the age to these values:
#   3, 8, 15, 30, 70
# Make sure each one gives the correct output.
#
# Hint: Use comparison operators like >= and <= or chained
#       comparisons like 5 <= age <= 12
# ============================================

# YOUR CODE HERE:



# Expected output example (for age = 30):
# Age: 30
# Ticket type: Adult
# Price: $12.00

# Expected output example (for age = 3):
# Age: 3
# Ticket type: Free
# Price: $0.00


# ============================================
# --- BONUS: Add day-of-week discount ---
# If it's "Tuesday", all tickets are half price.
# Create a 'day' variable and add this logic.
# ============================================

# YOUR CODE HERE (Bonus):



# Expected output example (age = 30, day = "Tuesday"):
# Age: 30
# Day: Tuesday
# Ticket type: Adult
# Regular price: $12.00
# Tuesday discount: 50% off!
# Final price: $6.00
