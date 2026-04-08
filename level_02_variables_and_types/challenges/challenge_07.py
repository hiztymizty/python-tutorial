# ============================================
# Level 2 - Challenge 7: Format a Receipt
# ============================================
#
# Create a beautifully formatted receipt/invoice
# using f-strings!
#
# Your receipt should include:
# - A store name (centered, in a header)
# - A date
# - At least 4 items with:
#   - Item name (left-aligned)
#   - Quantity (right-aligned)
#   - Unit price (right-aligned, 2 decimal places)
#   - Line total (right-aligned, 2 decimal places)
# - A subtotal
# - Tax (use 8.5% tax rate)
# - Grand total
# - A thank-you message
#
# Hint: Use these f-string features:
#   {text:<20}     Left-align in 20 chars
#   {text:>10}     Right-align in 10 chars
#   {text:^30}     Center in 30 chars
#   {num:.2f}      2 decimal places
#   {num:>8.2f}    Right-align, 2 decimal places
#   {"="*40}       Repeat characters
# ============================================

# YOUR CODE HERE:

# Define your items (you can use variables, tuples, or a list)
# Example:
# item1_name = "Laptop Stand"
# item1_qty = 1
# item1_price = 29.99

# Calculate totals for each item, subtotal, tax, and grand total

# Print the receipt using f-strings for formatting



# Expected output example:
# ==========================================
#            TECH GADGET STORE
#          123 Main St, Suite 4
# ==========================================
#  Date: 2026-04-02
# ------------------------------------------
#  Item                 Qty   Price    Total
# ------------------------------------------
#  Laptop Stand           1  $29.99  $29.99
#  USB-C Cable            3   $8.99  $26.97
#  Wireless Mouse         1  $24.50  $24.50
#  Screen Cleaner         2   $5.99  $11.98
# ------------------------------------------
#  Subtotal:                         $93.44
#  Tax (8.5%):                        $7.94
# ==========================================
#  TOTAL:                           $101.38
# ==========================================
#
#      Thank you for shopping with us!
#         Have a wonderful day!
