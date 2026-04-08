# ============================================
# Level 7 - Challenge 5: Custom Exception for Age Validation
# ============================================
# MISSION: Create a custom exception hierarchy for validating
#          user ages in a registration system.
#
# Instructions:
# 1. Create these custom exceptions:
#    - AgeValidationError (base)
#    - AgeTooYoungError (under minimum age)
#    - AgeTooOldError (over maximum age)
#    - InvalidAgeFormatError (not a valid number)
# 2. Write a validate_age() function that raises appropriate errors
# 3. Write a register_user() function that uses validate_age()
# 4. Test with various inputs
# ============================================

# ============================================
# YOUR CODE HERE
# ============================================

# Hint 1: Each exception class inherits from the one above it (or Exception)
# Hint 2: Add useful attributes (like min_age, max_age, actual_age)
# Hint 3: Use the __init__ method to customize the error message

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

# --- Custom Exceptions ---

class AgeValidationError(Exception):
    """Base exception for age validation problems."""
    pass


class AgeTooYoungError(AgeValidationError):
    """Raised when the age is below the minimum requirement."""
    def __init__(self, age, min_age):
        self.age = age
        self.min_age = min_age
        super().__init__(
            f"Age {age} is too young. Minimum age is {min_age}."
        )


class AgeTooOldError(AgeValidationError):
    """Raised when the age is above the maximum allowed."""
    def __init__(self, age, max_age):
        self.age = age
        self.max_age = max_age
        super().__init__(
            f"Age {age} exceeds maximum allowed age of {max_age}."
        )


class InvalidAgeFormatError(AgeValidationError):
    """Raised when the age input is not a valid number."""
    def __init__(self, value):
        self.value = value
        super().__init__(
            f"'{value}' is not a valid age. Please enter a whole number."
        )


# --- Validation Function ---

def validate_age(age_input, min_age=13, max_age=120):
    """
    Validate an age value.

    Args:
        age_input: The age to validate (can be string or int)
        min_age: Minimum allowed age (default 13)
        max_age: Maximum allowed age (default 120)

    Returns:
        int: The validated age

    Raises:
        InvalidAgeFormatError: If input is not a valid integer
        AgeTooYoungError: If age is below minimum
        AgeTooOldError: If age is above maximum
    """
    # Check format
    try:
        age = int(age_input)
    except (ValueError, TypeError):
        raise InvalidAgeFormatError(age_input)

    # Check range
    if age < min_age:
        raise AgeTooYoungError(age, min_age)
    if age > max_age:
        raise AgeTooOldError(age, max_age)

    return age


# --- Registration Function ---

def register_user(name, age_input):
    """Register a user with age validation."""
    print(f"\n  Registering '{name}' with age '{age_input}'...")

    try:
        validated_age = validate_age(age_input)
    except InvalidAgeFormatError as e:
        print(f"  REJECTED: {e}")
        print(f"  (Bad input: '{e.value}')")
        return False
    except AgeTooYoungError as e:
        print(f"  REJECTED: {e}")
        print(f"  (Need to be at least {e.min_age}, but got {e.age})")
        return False
    except AgeTooOldError as e:
        print(f"  REJECTED: {e}")
        print(f"  (Maximum is {e.max_age}, but got {e.age})")
        return False
    except AgeValidationError as e:
        # Catch any other age validation errors
        print(f"  REJECTED: {e}")
        return False
    else:
        print(f"  ACCEPTED: {name} (age {validated_age}) registered!")
        return True


# --- TEST IT ---
print("=" * 50)
print("Testing Age Validation System")
print("=" * 50)

test_cases = [
    ("Alice", 25),       # Valid
    ("Bob", "30"),        # Valid (string input)
    ("Young Kid", 8),     # Too young
    ("Ancient One", 200), # Too old
    ("Bad Input", "abc"), # Not a number
    ("Decimal", "25.5"),  # Not an integer
    ("Negative", -5),     # Too young (negative)
    ("Teen", 13),         # Edge case: exactly minimum
    ("Senior", 120),      # Edge case: exactly maximum
    ("Empty", ""),        # Empty string
]

results = {"accepted": 0, "rejected": 0}
for name, age in test_cases:
    if register_user(name, age):
        results["accepted"] += 1
    else:
        results["rejected"] += 1

print("\n" + "=" * 50)
print(f"Results: {results['accepted']} accepted, {results['rejected']} rejected")
print("=" * 50)
