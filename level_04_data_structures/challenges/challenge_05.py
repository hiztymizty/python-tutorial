# ============================================
# Level 4 - Challenge 5: Simple Phone Book
# ============================================
#
# Build a phone book using a dictionary! Each person's name
# is the key, and their phone number is the value.
#
# --- TASK 1: Create the Phone Book ---
# Create a dictionary called "phone_book" with these entries:
#   Alice -> "555-0101"
#   Bob -> "555-0102"
#   Charlie -> "555-0103"
#   Diana -> "555-0104"
# Print the phone book.
#
# --- TASK 2: Look Up Numbers ---
# Look up Alice's number and print it.
# Look up Bob's number using .get() and print it.
# Try to look up "Eve" using .get() with a default message
# of "Contact not found". Print the result.
#
# --- TASK 3: Add and Update ---
# Add a new contact: Eve -> "555-0105"
# Update Charlie's number to "555-9999"
# Print the updated phone book.
#
# --- TASK 4: Delete a Contact ---
# Delete Bob from the phone book (use del or .pop()).
# If you use .pop(), print the removed number.
# Print the phone book after deletion.
#
# --- TASK 5: List All Contacts ---
# Print all contacts in a nicely formatted way:
# "  Alice: 555-0101"
# "  Charlie: 555-9999"
# etc.
# Use a for loop with .items()
#
# --- TASK 6: Search Feature ---
# Write code that searches for a name (store it in a variable
# called "search_name"). If found, print their number.
# If not found, print "Contact not found."
# Test with search_name = "Diana" and search_name = "Frank".
#
# Hint: Dictionaries are perfect for lookups -- that's their
# superpower! Use .get() for safe lookups that won't crash
# if the key doesn't exist.
# ============================================

# YOUR CODE HERE (Task 1):



# YOUR CODE HERE (Task 2):



# YOUR CODE HERE (Task 3):



# YOUR CODE HERE (Task 4):



# YOUR CODE HERE (Task 5):



# YOUR CODE HERE (Task 6):



# Expected output example:
# Phone book: {'Alice': '555-0101', 'Bob': '555-0102', 'Charlie': '555-0103', 'Diana': '555-0104'}
#
# Alice's number: 555-0101
# Bob's number: 555-0102
# Eve's number: Contact not found
#
# After adding Eve and updating Charlie:
# {'Alice': '555-0101', 'Bob': '555-0102', 'Charlie': '555-9999', 'Diana': '555-0104', 'Eve': '555-0105'}
#
# Removed Bob: 555-0102
# After deletion: {'Alice': '555-0101', 'Charlie': '555-9999', 'Diana': '555-0104', 'Eve': '555-0105'}
#
# --- All Contacts ---
#   Alice: 555-0101
#   Charlie: 555-9999
#   Diana: 555-0104
#   Eve: 555-0105
#
# Searching for 'Diana': 555-0104
# Searching for 'Frank': Contact not found
