# ============================================
# Level 6 - Lesson 5: Encapsulation
# ============================================
# Real-life analogy: Think of a TV.
# You use the REMOTE (buttons/methods) to change the channel or
# adjust the volume. You NEVER open the back of the TV and start
# rewiring circuits directly. The TV's internal wiring is HIDDEN
# from you. You interact only through the safe, simple interface
# (the remote). That's encapsulation.
#
# Another analogy: an ATM. You don't reach into the vault to grab
# cash. You use the screen and buttons (the interface). The money,
# the counting mechanism, the security -- all hidden inside.
#
# What you'll learn:
# - Public attributes (accessible from anywhere)
# - "Private" attributes with _ convention (a polite hint)
# - Name mangling with __ (harder to access from outside)
# - @property decorator -- getters and setters the Python way
# - Why encapsulation makes your code safer and cleaner
# ============================================


# --- THE CODE ---

# ---- Public attributes (wide open, anyone can read/change) ----
print("=== PUBLIC ATTRIBUTES ===")
print()

# By default, ALL attributes in Python are public.
# Anyone can read them, change them, even break them.

class Dog:
    def __init__(self, name, age):
        self.name = name    # Public -- anyone can access
        self.age = age      # Public -- anyone can access


buddy = Dog("Buddy", 3)
print(f"Name: {buddy.name}")   # Reading -- totally fine
print(f"Age: {buddy.age}")

buddy.age = 5                  # Changing -- also fine
print(f"New age: {buddy.age}")

buddy.age = -100               # Uh oh... a dog can't be -100 years old!
print(f"Broken age: {buddy.age}")  # Python doesn't stop you

# The problem: with fully public attributes, ANYONE can set
# ANY value, even nonsense. There's no protection.


# ---- "Private" attributes with single underscore _ ----
print()
print("=== SINGLE UNDERSCORE _ (Convention) ===")
print()

# In Python, putting an underscore before a name like _balance
# is a CONVENTION (a polite hint). It says:
# "Hey, this is internal. Please don't touch it directly."
#
# It's like a sign on a door that says "Staff Only".
# You CAN still walk through it, but you SHOULDN'T.

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner        # Public -- everyone should see the owner
        self._balance = balance   # "Private" by convention -- don't touch!

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"  Deposited ${amount:.2f}. New balance: ${self._balance:.2f}")
        else:
            print("  Deposit amount must be positive!")

    def withdraw(self, amount):
        if amount > self._balance:
            print("  Insufficient funds!")
        elif amount <= 0:
            print("  Withdrawal amount must be positive!")
        else:
            self._balance -= amount
            print(f"  Withdrew ${amount:.2f}. New balance: ${self._balance:.2f}")

    def get_balance(self):
        return self._balance


account = BankAccount("Alice", 1000)
account.deposit(500)
account.withdraw(200)
print(f"  Balance: ${account.get_balance():.2f}")

# You CAN still access _balance directly (Python won't stop you):
print(f"  Direct access: ${account._balance:.2f}")  # Works, but don't do this!

# The underscore is a gentleman's agreement:
# "I trust you not to mess with my internals."


# ---- Name mangling with double underscore __ ----
print()
print("=== DOUBLE UNDERSCORE __ (Name Mangling) ===")
print()

# A double underscore before a name like __secret triggers
# "name mangling" -- Python renames the attribute behind the scenes
# to make it HARDER (but not impossible) to access from outside.

class SecureAccount:
    def __init__(self, owner, balance, pin):
        self.owner = owner          # Public
        self._balance = balance     # Convention: private
        self.__pin = pin            # Name mangled: HARDER to access

    def verify_pin(self, entered_pin):
        """The safe way to check the PIN -- through a method."""
        if entered_pin == self.__pin:
            print(f"  PIN verified for {self.owner}!")
            return True
        else:
            print(f"  Wrong PIN!")
            return False

    def get_balance(self, entered_pin):
        if self.verify_pin(entered_pin):
            return self.__balance if hasattr(self, '_SecureAccount__balance') else self._balance
        return None


secure = SecureAccount("Bob", 5000, 1234)

# Public: works fine
print(f"Owner: {secure.owner}")

# Single underscore: works (but you shouldn't)
print(f"Balance: ${secure._balance:.2f}")

# Double underscore: this FAILS!
try:
    print(secure.__pin)
except AttributeError as e:
    print(f"Error: {e}")
    print("  Python hid __pin! You can't access it directly.")

# But Python didn't truly hide it. It renamed it:
# __pin becomes _SecureAccount__pin (class name + attribute name)
print(f"  Mangled name access: {secure._SecureAccount__pin}")
print("  (You CAN access it, but it's ugly and you clearly shouldn't.)")

# Summary of access levels:
print()
print("  name      = Public (anyone can use it)")
print("  _name     = Protected by convention (please don't touch)")
print("  __name    = Name mangled (hard to access, not truly hidden)")


# ---- @property -- The Pythonic way to protect attributes ----
print()
print()
print("=== @property DECORATOR ===")
print()

# The @property decorator lets you:
# 1. Access an attribute like normal: account.balance
# 2. But behind the scenes, Python runs a METHOD
# 3. That method can validate, calculate, or protect data
#
# It's like a smart TV remote: you press "Volume Up" and the TV
# handles everything internally (checking max volume, etc.)

class SmartBankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance     # Store it privately

    # GETTER -- lets you READ the balance like an attribute
    @property
    def balance(self):
        """This runs when you do: account.balance"""
        return self._balance

    # SETTER -- lets you SET the balance with validation
    @balance.setter
    def balance(self, value):
        """This runs when you do: account.balance = 500"""
        if value < 0:
            print(f"  ERROR: Balance cannot be negative! Keeping ${self._balance:.2f}")
        else:
            self._balance = value

    def deposit(self, amount):
        if amount > 0:
            self.balance = self._balance + amount  # Uses the setter!
            print(f"  Deposited ${amount:.2f}. Balance: ${self.balance:.2f}")
        else:
            print("  Amount must be positive!")

    def withdraw(self, amount):
        if amount > self._balance:
            print("  Insufficient funds!")
        elif amount <= 0:
            print("  Amount must be positive!")
        else:
            self.balance = self._balance - amount  # Uses the setter!
            print(f"  Withdrew ${amount:.2f}. Balance: ${self.balance:.2f}")


smart = SmartBankAccount("Charlie", 1000)

# You read .balance like a normal attribute -- but it runs the getter!
print(f"Balance: ${smart.balance:.2f}")

# You set .balance like normal -- but it runs the setter with validation!
smart.balance = 2000
print(f"New balance: ${smart.balance:.2f}")

# Try setting a negative balance -- the setter BLOCKS it!
smart.balance = -500
print(f"Balance after bad set: ${smart.balance:.2f}")  # Still 2000!

print()
smart.deposit(300)
smart.withdraw(100)


# ---- More @property examples ----
print()
print("=== MORE @property EXAMPLES ===")
print()

# Properties can also be CALCULATED (no stored value needed)

class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if value <= 0:
            print("  Radius must be positive!")
        else:
            self._radius = value

    @property
    def diameter(self):
        """Calculated from radius -- no separate storage needed!"""
        return self._radius * 2

    @property
    def area(self):
        """Calculated from radius -- always up to date!"""
        import math
        return math.pi * self._radius ** 2


circle = Circle(5)
print(f"Radius: {circle.radius}")
print(f"Diameter: {circle.diameter}")     # Calculated on the fly!
print(f"Area: {circle.area:.2f}")         # Calculated on the fly!

circle.radius = 10                         # Uses the setter
print(f"\nNew radius: {circle.radius}")
print(f"Diameter: {circle.diameter}")     # Automatically updated!
print(f"Area: {circle.area:.2f}")

circle.radius = -3                         # Setter blocks it
print(f"Radius after bad set: {circle.radius}")  # Still 10


# ---- Complete example: Person with protected age ----
print()
print()
print("=== COMPLETE EXAMPLE: Person ===")
print()

class Person:
    def __init__(self, name, age, email):
        self.name = name        # Public: anyone can see your name
        self.age = age          # Uses the setter (validation!)
        self._email = email     # Convention: somewhat private

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if not isinstance(value, int):
            raise ValueError("Age must be a whole number!")
        if value < 0 or value > 150:
            raise ValueError(f"Age {value} is not realistic!")
        self._age = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError(f"'{value}' is not a valid email!")
        self._email = value

    @property
    def birth_year(self):
        """Approximate birth year -- calculated, not stored."""
        return 2026 - self._age

    def introduce(self):
        return f"Hi, I'm {self.name}, age {self.age}. Email: {self.email}"


alice = Person("Alice", 30, "alice@example.com")
print(alice.introduce())
print(f"Birth year (approx): {alice.birth_year}")

# Changing age with validation
alice.age = 31
print(f"Happy birthday! Now {alice.age} years old.")

# Try invalid values
try:
    alice.age = -5
except ValueError as e:
    print(f"Error: {e}")

try:
    alice.email = "not-an-email"
except ValueError as e:
    print(f"Error: {e}")

print(f"\nAlice is still fine: {alice.introduce()}")


# ---- The TV remote analogy in code ----
print()
print()
print("=== THE TV REMOTE ANALOGY ===")
print()

class TV:
    def __init__(self):
        self._channel = 1        # Internal state (hidden)
        self._volume = 50        # Internal state (hidden)
        self._is_on = False      # Internal state (hidden)
        self.__brand_code = "XJ9"  # Very internal!

    @property
    def channel(self):
        if not self._is_on:
            return "TV is off"
        return self._channel

    @property
    def volume(self):
        if not self._is_on:
            return "TV is off"
        return self._volume

    # THE REMOTE BUTTONS (methods = your interface)
    def power(self):
        self._is_on = not self._is_on
        state = "ON" if self._is_on else "OFF"
        print(f"  TV is now {state}")

    def channel_up(self):
        if self._is_on:
            self._channel = min(self._channel + 1, 999)
            print(f"  Channel: {self._channel}")
        else:
            print("  Turn on the TV first!")

    def channel_down(self):
        if self._is_on:
            self._channel = max(self._channel - 1, 1)
            print(f"  Channel: {self._channel}")
        else:
            print("  Turn on the TV first!")

    def volume_up(self):
        if self._is_on:
            self._volume = min(self._volume + 10, 100)
            print(f"  Volume: {self._volume}")
        else:
            print("  Turn on the TV first!")

    def volume_down(self):
        if self._is_on:
            self._volume = max(self._volume - 10, 0)
            print(f"  Volume: {self._volume}")
        else:
            print("  Turn on the TV first!")


# You interact with the TV through its "remote" (methods)
my_tv = TV()
my_tv.channel_up()      # Can't -- TV is off
my_tv.power()           # Turn it on
my_tv.channel_up()      # Now it works
my_tv.channel_up()
my_tv.volume_up()
my_tv.volume_down()

# You DON'T do this (reaching inside the TV):
# my_tv._channel = 999       # Bad! Use channel_up() instead
# my_tv._volume = -50        # Bad! Use volume_up/down() instead
# my_tv.__brand_code = "???" # Can't easily access (name mangled)

print(f"\n  Current channel: {my_tv.channel}")
print(f"  Current volume: {my_tv.volume}")


# --- WHAT JUST HAPPENED? ---
#
# 1. PUBLIC ATTRIBUTES (no underscore) are fully accessible.
#    Anyone can read or write buddy.name, buddy.age.
#    Problem: no protection against bad values (age = -100).
#
# 2. SINGLE UNDERSCORE (_balance) is a CONVENTION.
#    It says "this is internal, please don't touch."
#    Python doesn't enforce it -- it's a trust-based system.
#
# 3. DOUBLE UNDERSCORE (__pin) triggers NAME MANGLING.
#    Python renames it to _ClassName__pin behind the scenes.
#    It's harder to access but NOT truly private.
#
# 4. @property is the PYTHONIC way to control access.
#    You read/write attributes normally: account.balance = 500
#    But behind the scenes, getter/setter methods run.
#    The setter can VALIDATE, REJECT, or TRANSFORM the value.
#
# 5. Properties can also be CALCULATED (circle.area, person.birth_year).
#    They look like attributes but compute their value every time.
#
# 6. The TV remote analogy: use the INTERFACE (methods/properties),
#    don't rewire the INTERNALS (private attributes) directly.


# --- KEY TAKEAWAYS ---
#
# 1. Encapsulation = bundle data + behavior and control access.
#    Protect your object's internals from outside interference.
#
# 2. Python doesn't have TRUE private attributes (unlike Java/C++).
#    It relies on conventions and name mangling.
#
# 3. Access levels in Python:
#    name    --> Public (use freely)
#    _name   --> Protected by convention (internal, don't touch)
#    __name  --> Name mangled (hard to access, for strong hints)
#
# 4. @property = the Pythonic way to make "smart" attributes.
#    @property          --> the getter (runs when you READ)
#    @name.setter       --> the setter (runs when you WRITE)
#
# 5. Properties give you the best of both worlds:
#    - Clean syntax: account.balance (looks like a simple attribute)
#    - Protection: validation runs behind the scenes
#
# 6. "We are all consenting adults here" -- Python trusts you.
#    Conventions (_name) are usually enough. Use @property when
#    you need actual validation.


# --- TRY IT YOURSELF ---
#
# 1. Create a Temperature class with a @property for celsius.
#    - The setter should reject values below -273.15 (absolute zero).
#    - Add a @property for fahrenheit that calculates from celsius.
#
# 2. Create a Password class:
#    - Store the password with double underscore (__password).
#    - Add a method check_password(attempt) that returns True/False.
#    - Try to access __password from outside. What happens?
#
# 3. Modify the TV class to add a mute() method:
#    - It should save the current volume, then set volume to 0.
#    - Calling mute() again should restore the saved volume.
#
# 4. Create a Student class where:
#    - name is public
#    - _grades is a list (protected by convention)
#    - Use @property to create a "gpa" that calculates from _grades
#    - Add add_grade(grade) that only accepts values 0-100
