# ============================================
# Level 6 - Challenge 4: BankAccount Class
# ============================================
# Task:
# Create a BankAccount class with:
#   - Attributes: owner, balance (starts at 0)
#   - Methods:
#     deposit(amount)  -- add money (reject negative amounts)
#     withdraw(amount) -- remove money (reject if insufficient funds)
#     get_balance()    -- return current balance
#     show_history()   -- show all transactions
#
# Requirements:
#   - Keep a transaction history (list of strings)
#   - Each deposit/withdraw should add to the history
#   - Print clear messages for each operation
#   - Handle edge cases (negative amounts, overdraft)
#
# Test with multiple accounts and operations.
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
        self.balance = initial_balance
        self.history = []

        if initial_balance > 0:
            self.history.append(f"Account opened with ${initial_balance:.2f}")

    def deposit(self, amount):
        if amount <= 0:
            print(f"  ERROR: Deposit amount must be positive! (got ${amount:.2f})")
            return False
        self.balance += amount
        self.history.append(f"Deposited: +${amount:.2f} (balance: ${self.balance:.2f})")
        print(f"  Deposited ${amount:.2f}. Balance: ${self.balance:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print(f"  ERROR: Withdrawal amount must be positive! (got ${amount:.2f})")
            return False
        if amount > self.balance:
            print(f"  ERROR: Insufficient funds! Balance: ${self.balance:.2f}, "
                  f"requested: ${amount:.2f}")
            self.history.append(f"FAILED withdrawal: ${amount:.2f} (insufficient funds)")
            return False
        self.balance -= amount
        self.history.append(f"Withdrew: -${amount:.2f} (balance: ${self.balance:.2f})")
        print(f"  Withdrew ${amount:.2f}. Balance: ${self.balance:.2f}")
        return True

    def get_balance(self):
        return self.balance

    def show_history(self):
        print(f"\n  === Transaction History for {self.owner} ===")
        if not self.history:
            print("  (no transactions)")
        for i, entry in enumerate(self.history, 1):
            print(f"  {i}. {entry}")
        print(f"  Current balance: ${self.balance:.2f}")
        print()


# --- Test it! ---
print("=== Alice's Account ===")
alice = BankAccount("Alice", 1000)
alice.deposit(500)
alice.deposit(250.75)
alice.withdraw(100)
alice.withdraw(2000)     # Should fail
alice.deposit(-50)       # Should fail
alice.show_history()

print("=== Bob's Account ===")
bob = BankAccount("Bob")  # Starts at $0
bob.deposit(100)
bob.withdraw(50)
bob.withdraw(75)          # Should fail
bob.deposit(200)
bob.show_history()

# Check balances
print("=== Final Balances ===")
print(f"  Alice: ${alice.get_balance():.2f}")
print(f"  Bob: ${bob.get_balance():.2f}")
