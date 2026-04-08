# ============================================
# Level 7 - Challenge 11: Extract Phone Numbers with Regex
# ============================================
# MISSION: Use regular expressions to find and format phone numbers
#          from a block of text.
#
# Instructions:
# 1. Write a function that finds ALL phone numbers in various formats
# 2. Normalize them to a standard format: (XXX) XXX-XXXX
# 3. Handle these formats:
#    - (555) 123-4567
#    - 555-123-4567
#    - 555.123.4567
#    - 5551234567
#    - 555 123 4567
#    - 1-555-123-4567 (with country code)
# 4. Report how many were found and list them
# ============================================

import re

# --- THE TEXT TO SEARCH ---
sample_text = """
COMPANY DIRECTORY
=================

Main Office: (555) 234-5678
Fax: 555-234-5679
Toll Free: 1-800-555-0100

EMPLOYEES:
- Alice Johnson, ext. 101, mobile: 555.987.6543
- Bob Smith, ext. 102, mobile: (555) 111-2222
- Charlie Brown, ext. 103, mobile: 5553334444
- Diana Prince, ext. 104, mobile: 555 444 5555
- Eve Wilson, ext. 105, mobile: 1-555-666-7777

EMERGENCY CONTACTS:
Police: 911
Fire: 911
Hospital: (555) 999-0000
Poison Control: 1-800-222-1222

NOTE: Extensions (like ext. 101) are NOT phone numbers.
The number 12345 is also not a phone number.
Room numbers like 1234567 should not match either.
"""


# ============================================
# YOUR CODE HERE
# ============================================

# Hint 1: Build a regex pattern that handles multiple formats
# Hint 2: Use groups () to capture area code and number parts
# Hint 3: Use re.findall() to get all matches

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

def find_phone_numbers(text):
    """Find all phone numbers in text, in various formats."""
    # Pattern handles:
    # Optional country code: 1-
    # Area code: (555) or 555 followed by separator
    # Rest: 123-4567 or 123.4567 or 123 4567 or 1234567
    pattern = r"""
        (?:1[-.\s])?               # Optional country code "1-"
        \(?                        # Optional opening parenthesis
        (\d{3})                    # Area code (captured in group 1)
        \)?                        # Optional closing parenthesis
        [-.\s]?                    # Optional separator
        (\d{3})                    # First three digits (group 2)
        [-.\s]?                    # Optional separator
        (\d{4})                    # Last four digits (group 3)
    """
    matches = re.findall(pattern, text, re.VERBOSE)
    return matches


def normalize_phone(area_code, first_three, last_four):
    """Convert phone number parts to standard format."""
    return f"({area_code}) {first_three}-{last_four}"


def extract_and_format(text):
    """Find all phone numbers and format them consistently."""
    raw_matches = find_phone_numbers(text)

    formatted = []
    for area, first, last in raw_matches:
        formatted.append(normalize_phone(area, first, last))

    return formatted


# --- RUN IT ---
print("=" * 50)
print("Phone Number Extractor")
print("=" * 50)

print("\nSearching text for phone numbers...\n")

phone_numbers = extract_and_format(sample_text)

print(f"Found {len(phone_numbers)} phone numbers:\n")
for i, phone in enumerate(phone_numbers, 1):
    print(f"  {i:2d}. {phone}")

# --- Bonus: Remove duplicates ---
print(f"\nUnique phone numbers: {len(set(phone_numbers))}")
unique = sorted(set(phone_numbers))
for phone in unique:
    print(f"  {phone}")


# --- Bonus: Validate a phone number ---
print("\n" + "=" * 50)
print("Phone Number Validator")
print("=" * 50)

def is_valid_phone(phone_str):
    """Check if a string is a valid US phone number."""
    pattern = r"^(?:1[-.\s]?)?\(?(\d{3})\)?[-.\s]?(\d{3})[-.\s]?(\d{4})$"
    match = re.match(pattern, phone_str.strip())
    if match:
        return normalize_phone(match.group(1), match.group(2), match.group(3))
    return None

test_numbers = [
    "(555) 123-4567",
    "555-123-4567",
    "555.123.4567",
    "5551234567",
    "1-555-123-4567",
    "123",              # Too short
    "abc-def-ghij",     # Not numbers
    "555-12-3456",      # Wrong grouping
]

print("\nValidation tests:")
for number in test_numbers:
    result = is_valid_phone(number)
    if result:
        print(f"  '{number}' -> VALID -> {result}")
    else:
        print(f"  '{number}' -> INVALID")

print("\n" + "=" * 50)
print("Challenge complete!")
print("=" * 50)
