# ============================================
# Level 7 - Lesson 5: Custom Exceptions
# ============================================
# Real-life analogy: CUSTOM WARNING SIGNS.
#
# Think of road signs. Standard signs cover most situations: STOP,
# YIELD, SPEED LIMIT. But sometimes you need a custom sign:
# "CAUTION: DUCKS CROSSING" or "WARNING: LOW-FLYING AIRCRAFT".
#
# Python has built-in exceptions for common errors (ValueError, etc.),
# but sometimes your program has SPECIFIC problems that need SPECIFIC
# error messages. That's when you create custom exceptions.
#
# What you'll learn:
# - The `raise` keyword — triggering errors on purpose
# - Creating your own exception classes
# - When and why to create custom exceptions
# - Exception hierarchy (how exceptions are organized)
# - Practical example: validation errors
# ============================================


# ============================================
# PART 1: The raise Keyword — Triggering Errors
# ============================================

print("=" * 50)
print("PART 1: The raise keyword")
print("=" * 50)

# Sometimes YOU want to cause an error on purpose.
# Why? To stop the program when something is WRONG.
# It's like pulling the fire alarm — yes, it disrupts things,
# but it prevents bigger problems.

def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    if age > 150:
        raise ValueError("Age cannot be over 150!")
    print(f"Age set to {age}.")

# Let's test it:
try:
    set_age(25)      # This works fine
    set_age(-5)      # This will RAISE an error
except ValueError as e:
    print(f"Error: {e}")

# --- WHAT JUST HAPPENED? ---
# Line 1: set_age(25) works — 25 is valid, prints "Age set to 25."
# Line 2: set_age(-5) hits the "if age < 0" check
# Line 3: raise ValueError("Age cannot be negative!") CREATES an error
# Line 4: The except block catches it and prints the message
#
# raise is like saying: "Something is wrong, and I REFUSE to continue!"


# ============================================
# PART 2: Creating Your First Custom Exception
# ============================================

print("\n" + "=" * 50)
print("PART 2: Creating custom exceptions")
print("=" * 50)

# A custom exception is just a class that inherits from Exception.
# Yes, it can really be that simple!

class NegativeAgeError(Exception):
    """Raised when someone tries to set a negative age."""
    pass

# That's it! Let's use it:

def set_age_v2(age):
    if age < 0:
        raise NegativeAgeError(f"Age cannot be negative, got {age}")
    print(f"Age set to {age}.")

try:
    set_age_v2(-3)
except NegativeAgeError as e:
    print(f"Custom error caught: {e}")

# --- WHAT JUST HAPPENED? ---
# Line 1: class NegativeAgeError(Exception): creates a new exception type
# Line 2: It inherits from Exception (the base class for all exceptions)
# Line 3: pass means "nothing special, just the name is enough"
# Line 4: raise NegativeAgeError(...) triggers OUR custom error
# Line 5: except NegativeAgeError catches ONLY our specific error


# ============================================
# PART 3: Custom Exceptions with Extra Information
# ============================================

print("\n" + "=" * 50)
print("PART 3: Custom exceptions with extra info")
print("=" * 50)

# You can add attributes to your exception to carry more information.

class ValidationError(Exception):
    """Raised when data validation fails."""
    def __init__(self, field, value, message):
        self.field = field       # Which field had the problem
        self.value = value       # What the bad value was
        self.message = message   # What went wrong
        # Call the parent class constructor with the message
        super().__init__(f"{field}: {message} (got: {value})")

def validate_email(email):
    if "@" not in email:
        raise ValidationError("email", email, "must contain @")
    if "." not in email.split("@")[1]:
        raise ValidationError("email", email, "domain must have a dot")
    return True

# Test it:
emails_to_test = ["alice@example.com", "bad-email", "missing@dot"]

for email in emails_to_test:
    try:
        validate_email(email)
        print(f"  '{email}' is valid!")
    except ValidationError as e:
        print(f"  '{email}' INVALID -> {e}")
        print(f"    Field: {e.field}, Value: {e.value}")

# --- WHAT JUST HAPPENED? ---
# Our ValidationError carries THREE pieces of info: field, value, message.
# When we catch it, we can access e.field, e.value, etc.
# super().__init__(...) sets the main error message (what str(e) returns).


# ============================================
# PART 4: Exception Hierarchy
# ============================================

print("\n" + "=" * 50)
print("PART 4: Exception hierarchy")
print("=" * 50)

# Exceptions form a family tree (hierarchy). Here's a simplified version:
#
# BaseException              (the grandparent of ALL exceptions)
# +-- Exception              (the parent of most exceptions you'll use)
# |   +-- ValueError
# |   +-- TypeError
# |   +-- KeyError
# |   +-- FileNotFoundError
# |   +-- (your custom exceptions go here!)
# +-- KeyboardInterrupt      (when user presses Ctrl+C)
# +-- SystemExit             (when the program exits)
#
# Rule: Always inherit from Exception, not BaseException.
# BaseException includes things like KeyboardInterrupt that you
# usually DON'T want to catch.

# You can create your OWN hierarchy too:

class AppError(Exception):
    """Base exception for our application."""
    pass

class DatabaseError(AppError):
    """Database-related errors."""
    pass

class ConnectionError_(AppError):
    """Network connection errors."""
    pass

class AuthenticationError(AppError):
    """Login/auth errors."""
    pass

# Now you can catch ALL app errors with one except:
try:
    raise DatabaseError("Cannot connect to database")
except AppError as e:
    # This catches DatabaseError, ConnectionError_, AND AuthenticationError
    print(f"App error: {type(e).__name__}: {e}")

# Or catch specific ones:
try:
    raise AuthenticationError("Invalid password")
except AuthenticationError as e:
    print(f"Auth error: {e}")
except AppError as e:
    print(f"Other app error: {e}")

# --- WHAT JUST HAPPENED? ---
# DatabaseError and AuthenticationError are both children of AppError.
# "except AppError" catches ANY child of AppError (like a big net).
# Put SPECIFIC exceptions BEFORE general ones in your except blocks!


# ============================================
# PART 5: When to Create Custom Exceptions
# ============================================

print("\n" + "=" * 50)
print("PART 5: When to create custom exceptions")
print("=" * 50)

# Create custom exceptions when:
# 1. Built-in exceptions aren't specific enough
# 2. You want to carry extra info about the error
# 3. You want callers to handle YOUR errors differently
# 4. You're building a library or large application

# DON'T create custom exceptions when:
# 1. A built-in exception works perfectly (just use ValueError!)
# 2. You only need it once (just raise ValueError with a message)

# --- Good use case: User registration system ---

class RegistrationError(Exception):
    """Base exception for registration problems."""
    pass

class UsernameTakenError(RegistrationError):
    """Raised when the desired username is already in use."""
    def __init__(self, username):
        self.username = username
        super().__init__(f"Username '{username}' is already taken")

class PasswordTooWeakError(RegistrationError):
    """Raised when the password doesn't meet requirements."""
    def __init__(self, password, reasons):
        self.reasons = reasons
        super().__init__(f"Password too weak: {', '.join(reasons)}")

class InvalidEmailError(RegistrationError):
    """Raised when the email format is invalid."""
    def __init__(self, email):
        self.email = email
        super().__init__(f"Invalid email: '{email}'")


# ============================================
# PART 6: Practical Example — User Registration
# ============================================

print("\n" + "=" * 50)
print("PART 6: Practical — User registration")
print("=" * 50)

# Simulated database of existing users
existing_users = {"alice", "bob", "charlie"}

def register_user(username, password, email):
    """Register a new user with validation."""

    # Check username
    if len(username) < 3:
        raise RegistrationError("Username must be at least 3 characters")
    if username.lower() in existing_users:
        raise UsernameTakenError(username)

    # Check password strength
    problems = []
    if len(password) < 8:
        problems.append("must be at least 8 characters")
    if not any(c.isupper() for c in password):
        problems.append("must contain an uppercase letter")
    if not any(c.isdigit() for c in password):
        problems.append("must contain a digit")
    if problems:
        raise PasswordTooWeakError(password, problems)

    # Check email
    if "@" not in email or "." not in email:
        raise InvalidEmailError(email)

    # All checks passed!
    existing_users.add(username.lower())
    return f"User '{username}' registered successfully!"

# Test with various inputs:
test_cases = [
    ("dave", "StrongPass1", "dave@email.com"),     # Should work
    ("alice", "StrongPass1", "alice@email.com"),    # Username taken
    ("eve", "weak", "eve@email.com"),               # Weak password
    ("frank", "StrongPass1", "not-an-email"),       # Bad email
]

for username, password, email in test_cases:
    try:
        result = register_user(username, password, email)
        print(f"  SUCCESS: {result}")
    except UsernameTakenError as e:
        print(f"  FAILED:  {e} (try a different name)")
    except PasswordTooWeakError as e:
        print(f"  FAILED:  {e}")
        for reason in e.reasons:
            print(f"           - {reason}")
    except InvalidEmailError as e:
        print(f"  FAILED:  {e}")
    except RegistrationError as e:
        # Catches any other registration error
        print(f"  FAILED:  {e}")


# ============================================
# PART 7: Re-raising Exceptions
# ============================================

print("\n" + "=" * 50)
print("PART 7: Re-raising exceptions")
print("=" * 50)

# Sometimes you want to catch an error, do something (like log it),
# then let it continue to propagate. Use "raise" by itself.

def process_data(data):
    try:
        result = int(data)
        return result * 2
    except ValueError:
        print(f"  [LOG] Bad data received: '{data}'")
        raise  # Re-raise the SAME exception!

try:
    process_data("abc")
except ValueError as e:
    print(f"  Caller caught it: {e}")


# ============================================
# PART 8: Exception Chaining (raise ... from ...)
# ============================================

print("\n" + "=" * 50)
print("PART 8: Exception chaining")
print("=" * 50)

# You can chain exceptions to show WHAT caused WHAT:

class ConfigError(Exception):
    """Error loading configuration."""
    pass

def load_config(filename):
    try:
        with open(filename) as f:
            return f.read()
    except FileNotFoundError as e:
        # Wrap the original error in a more descriptive one
        raise ConfigError(f"Could not load config: {filename}") from e

try:
    load_config("missing_config.yaml")
except ConfigError as e:
    print(f"Config error: {e}")
    if e.__cause__:
        print(f"Caused by: {e.__cause__}")

# --- WHAT JUST HAPPENED? ---
# "raise ... from e" links the new exception to the original one.
# This preserves the "chain" of what went wrong — very helpful for debugging.


# ============================================
# --- KEY TAKEAWAYS ---
# ============================================
# 1. raise lets you TRIGGER exceptions on purpose — to enforce rules
# 2. Custom exceptions are classes that inherit from Exception
# 3. They can carry extra data (fields, values, reasons, etc.)
# 4. Build exception hierarchies for complex applications
# 5. Catch specific exceptions BEFORE general ones
# 6. Use "raise" alone to re-raise the current exception
# 7. Use "raise NewError(...) from original" to chain exceptions
# 8. Only create custom exceptions when built-in ones aren't enough
#
# The custom signs analogy:
# - Built-in exceptions = standard road signs (STOP, YIELD)
# - Custom exceptions = custom signs (CAUTION: DUCKS CROSSING)
# - Exception hierarchy = categories (all duck signs under "animal signs")
# ============================================


# ============================================
# --- TRY IT YOURSELF ---
# ============================================
# Exercise 1: Create a TemperatureError exception hierarchy:
#             - TemperatureError (base)
#             - TooColdError (below minimum)
#             - TooHotError (above maximum)
#             Write a thermostat function that raises appropriate errors.
#
# Exercise 2: Create a BankAccount class with custom exceptions:
#             - InsufficientFundsError (trying to withdraw too much)
#             - NegativeAmountError (deposit/withdraw negative amount)
#             Test with various transactions.
#
# Exercise 3: Create a PasswordValidationError that carries a list
#             of ALL problems at once (not just the first one).
# ============================================
