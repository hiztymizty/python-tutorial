# ============================================
# Level 6 - Challenge 5: Private Balance with @property
# ============================================
# Task:
# Upgrade the BankAccount from Challenge 4:
#   - Make balance "private" using _balance
#   - Use @property to create a balance getter
#   - Use @balance.setter to VALIDATE:
#     * Balance cannot be set to a negative number
#     * Balance must be a number (int or float)
#   - Add a @property for "is_overdrawn" (True if balance < 0...
#     but our setter prevents this!)
#   - Add a @property for "account_summary" that returns a
#     formatted string with owner and balance
#
# Show that direct bad assignments are blocked.
# ============================================

# YOUR CODE HERE:

# class BankAccount:
#     ...


# ============================================
# SOLUTION (try it yourself first!)
# ============================================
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

class BankAccount:
    def __init__(self, owner, initial_balance=0):
        self.owner = owner
        self._balance = 0             # Private by convention
        self._history = []            # Also private
        self.__pin = None             # Name-mangled (extra private)

        # Use the property setter for validation even here
        if initial_balance > 0:
            self.balance = initial_balance
            self._history.append(f"Account opened with ${initial_balance:.2f}")

    @property
    def balance(self):
        """Get the current balance (read access)."""
        return self._balance

    @balance.setter
    def balance(self, value):
        """Set the balance with validation (write access)."""
        if not isinstance(value, (int, float)):
            raise ValueError(f"Balance must be a number, got {type(value).__name__}")
        if value < 0:
            raise ValueError(f"Balance cannot be negative! (tried to set ${value:.2f})")
        self._balance = value

    @property
    def is_overdrawn(self):
        """Check if account is overdrawn (calculated property)."""
        return self._balance < 0  # Our setter prevents this, but safety first!

    @property
    def account_summary(self):
        """Get a formatted account summary (calculated property)."""
        return f"Account: {self.owner} | Balance: ${self._balance:.2f}"

    def set_pin(self, pin):
        """Set the PIN (uses name-mangled attribute)."""
        if not isinstance(pin, int) or len(str(pin)) != 4:
            print("  PIN must be a 4-digit number!")
            return
        self.__pin = pin
        print(f"  PIN set for {self.owner}'s account.")

    def verify_pin(self, attempt):
        """Check if the PIN matches."""
        return attempt == self.__pin

    def deposit(self, amount):
        if amount <= 0:
            print(f"  ERROR: Deposit must be positive!")
            return False
        self._balance += amount
        self._history.append(f"Deposited: +${amount:.2f}")
        print(f"  Deposited ${amount:.2f}. Balance: ${self._balance:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print(f"  ERROR: Withdrawal must be positive!")
            return False
        if amount > self._balance:
            print(f"  ERROR: Insufficient funds! (balance: ${self._balance:.2f})")
            return False
        self._balance -= amount
        self._history.append(f"Withdrew: -${amount:.2f}")
        print(f"  Withdrew ${amount:.2f}. Balance: ${self._balance:.2f}")
        return True

    def show_history(self):
        print(f"\n  === {self.owner}'s History ===")
        for i, entry in enumerate(self._history, 1):
            print(f"  {i}. {entry}")
        print(f"  {self.account_summary}")


# --- Test the property-protected account ---
print("=== Creating Account ===")
account = BankAccount("Alice", 1000)
print(f"  {account.account_summary}")

# Reading balance through property
print(f"\n=== Reading Balance ===")
print(f"  Balance: ${account.balance:.2f}")   # Uses @property getter
print(f"  Is overdrawn? {account.is_overdrawn}")

# Normal operations
print(f"\n=== Normal Operations ===")
account.deposit(500)
account.withdraw(200)
print(f"  {account.account_summary}")

# Try to set a bad balance -- the setter blocks it!
print(f"\n=== Testing Validation ===")

try:
    account.balance = -500
except ValueError as e:
    print(f"  Blocked: {e}")

try:
    account.balance = "a million dollars"
except ValueError as e:
    print(f"  Blocked: {e}")

print(f"  Balance is still safe: ${account.balance:.2f}")

# PIN protection with name mangling
print(f"\n=== PIN Protection ===")
account.set_pin(1234)
print(f"  Verify correct PIN: {account.verify_pin(1234)}")
print(f"  Verify wrong PIN: {account.verify_pin(0000)}")

# Try to access __pin directly
try:
    print(account.__pin)
except AttributeError as e:
    print(f"  Can't access __pin: {e}")

account.show_history()
