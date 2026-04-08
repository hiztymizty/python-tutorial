# ============================================
# Level 6 - Lesson 7: Method Overriding
# ============================================
# Real-life analogy: A family recipe.
# Your grandma has a cookie recipe. Your mom inherited it but
# added chocolate chips (her twist). You inherited it and added
# sea salt on top (your twist). The BASE recipe is the same,
# but each generation CUSTOMIZED it.
#
# That's method overriding: the child class REPLACES or EXTENDS
# a method it inherited from the parent. Same method name,
# different (or enhanced) behavior.
#
# What you'll learn:
# - What method overriding is
# - How to completely REPLACE a parent's method
# - How to EXTEND a parent's method using super()
# - When and why to override methods
# ============================================


# --- THE CODE ---

# ---- Basic method overriding ----
print("=== BASIC METHOD OVERRIDING ===")
print()

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a generic animal sound."

    def describe(self):
        return f"{self.name} is an animal."


class Dog(Animal):
    def speak(self):
        # This REPLACES the parent's speak() entirely
        return f"{self.name} says: Woof! Woof!"


class Cat(Animal):
    def speak(self):
        # This also REPLACES the parent's speak()
        return f"{self.name} says: Meow!"


class Duck(Animal):
    def speak(self):
        return f"{self.name} says: Quack! Quack!"


# Each child has its OWN version of speak()
animals = [Dog("Buddy"), Cat("Whiskers"), Duck("Donald")]

for animal in animals:
    print(f"  {animal.speak()}")

# But describe() was NOT overridden, so all use the parent's version
print()
for animal in animals:
    print(f"  {animal.describe()}")  # Same for all -- from Animal

# How Python finds the right method:
# 1. buddy.speak() --> Does Dog have speak()? YES --> use Dog's version
# 2. buddy.describe() --> Does Dog have describe()? NO --> check Animal --> YES


# ---- Overriding __init__: adding new attributes ----
print()
print()
print("=== OVERRIDING __init__ ===")
print()

class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.speed = 0

    def accelerate(self, amount):
        self.speed += amount
        return f"{self.make} {self.model} speed: {self.speed} mph"

    def brake(self, amount):
        self.speed = max(0, self.speed - amount)
        return f"{self.make} {self.model} speed: {self.speed} mph"

    def describe(self):
        return f"{self.year} {self.make} {self.model}"


class ElectricCar(Vehicle):
    def __init__(self, make, model, year, battery_kwh):
        # Call parent's __init__ first -- set up make, model, year, speed
        super().__init__(make, model, year)
        # Then add ElectricCar-specific attributes
        self.battery_kwh = battery_kwh
        self.charge_level = 100  # percentage

    # Override describe() to include battery info
    def describe(self):
        return f"{self.year} {self.make} {self.model} ({self.battery_kwh}kWh, {self.charge_level}% charged)"

    # Override accelerate() to consume battery
    def accelerate(self, amount):
        if self.charge_level <= 0:
            return f"{self.make} {self.model}: Battery dead! Can't accelerate."
        self.speed += amount
        self.charge_level = max(0, self.charge_level - 2)
        return f"{self.make} {self.model} speed: {self.speed} mph (battery: {self.charge_level}%)"

    # New method (not in parent)
    def charge(self):
        self.charge_level = 100
        return f"{self.make} {self.model} fully charged!"


tesla = ElectricCar("Tesla", "Model 3", 2024, 75)
print(tesla.describe())                # Overridden version
print(tesla.accelerate(30))            # Overridden version (uses battery)
print(tesla.accelerate(20))            # Overridden version
print(tesla.brake(10))                 # Inherited from Vehicle (not overridden)
print(tesla.charge())                  # New method

# Compare with a regular Vehicle
honda = Vehicle("Honda", "Civic", 2023)
print()
print(honda.describe())               # Parent's version (no battery info)
print(honda.accelerate(30))           # Parent's version (no battery)


# ---- super() to EXTEND (not replace) a method ----
print()
print()
print("=== EXTEND WITH super() ===")
print()

# Sometimes you don't want to completely REPLACE the parent's method.
# You want to KEEP what the parent does AND add your own stuff.
# That's where super() shines.
#
# Analogy: Grandma's cookie recipe.
# You don't throw it away -- you follow it AND add chocolate chips.

class Logger:
    """Base logger that logs to the console."""

    def __init__(self):
        self.logs = []

    def log(self, message):
        entry = f"[LOG] {message}"
        self.logs.append(entry)
        print(f"  {entry}")

    def show_logs(self):
        print(f"  Total logs: {len(self.logs)}")
        for entry in self.logs:
            print(f"    {entry}")


class TimestampLogger(Logger):
    """Extends Logger by adding timestamps."""

    def log(self, message):
        from datetime import datetime
        timestamp = datetime.now().strftime("%H:%M:%S")
        timestamped_message = f"[{timestamp}] {message}"
        # Call parent's log() with the enhanced message
        super().log(timestamped_message)
        # Parent's log() handles storing and printing!


class PriorityLogger(Logger):
    """Extends Logger by adding priority levels."""

    def log(self, message, priority="INFO"):
        prioritized_message = f"({priority}) {message}"
        # Call parent's log() with the enhanced message
        super().log(prioritized_message)


print("Basic Logger:")
basic = Logger()
basic.log("Server started")
basic.log("User logged in")

print()
print("Timestamp Logger:")
ts_logger = TimestampLogger()
ts_logger.log("Server started")
ts_logger.log("User logged in")

print()
print("Priority Logger:")
p_logger = PriorityLogger()
p_logger.log("Server started", "INFO")
p_logger.log("Disk almost full", "WARNING")
p_logger.log("Database crashed", "CRITICAL")
p_logger.show_logs()  # Inherited from Logger -- still works!


# ---- The recipe analogy in code ----
print()
print()
print("=== THE RECIPE ANALOGY ===")
print()

class GrandmaRecipe:
    """Grandma's classic cookie recipe."""

    def make_cookies(self):
        steps = []
        steps.append("1. Mix flour, sugar, and butter")
        steps.append("2. Add eggs and vanilla")
        steps.append("3. Shape into rounds")
        steps.append("4. Bake at 350F for 12 minutes")
        return steps

    def display_recipe(self):
        print(f"  {self.__class__.__name__}:")
        for step in self.make_cookies():
            print(f"    {step}")


class MomRecipe(GrandmaRecipe):
    """Mom's version -- adds chocolate chips!"""

    def make_cookies(self):
        # Get ALL of grandma's steps first
        steps = super().make_cookies()
        # Insert Mom's twist before baking
        steps.insert(3, "3b. Fold in chocolate chips")  # Mom's addition!
        return steps


class MyRecipe(MomRecipe):
    """My version -- adds sea salt on top!"""

    def make_cookies(self):
        # Get ALL of Mom's steps (which includes Grandma's)
        steps = super().make_cookies()
        # Add my twist after baking
        steps.append("5. Sprinkle sea salt on top")  # My addition!
        return steps


grandma = GrandmaRecipe()
grandma.display_recipe()
print()

mom = MomRecipe()
mom.display_recipe()
print()

me = MyRecipe()
me.display_recipe()

# See how each generation KEEPS the previous recipe and adds to it?
# Grandma: 4 steps
# Mom: 5 steps (Grandma's 4 + chocolate chips)
# Me: 6 steps (Mom's 5 + sea salt)


# ---- When to override vs when to extend ----
print()
print()
print("=== OVERRIDE vs EXTEND ===")
print()

class Notification:
    def __init__(self, message):
        self.message = message
        self.sent = False

    def send(self):
        """Base send -- just marks as sent."""
        self.sent = True
        return f"Notification sent: {self.message}"

    def status(self):
        state = "sent" if self.sent else "pending"
        return f"[{state}] {self.message}"


class EmailNotification(Notification):
    def __init__(self, message, to_email):
        super().__init__(message)
        self.to_email = to_email

    # OVERRIDE completely: email sending is totally different
    def send(self):
        self.sent = True
        return f"Email sent to {self.to_email}: {self.message}"


class UrgentNotification(Notification):
    def __init__(self, message):
        super().__init__(f"URGENT: {message}")
        self.attempts = 0

    # EXTEND with super(): add retry logic around the base behavior
    def send(self):
        self.attempts += 1
        result = super().send()  # Do the base sending
        return f"{result} (attempt #{self.attempts})"


# Regular notification
note = Notification("Meeting at 3pm")
print(note.send())

# Email notification -- completely overridden send()
email = EmailNotification("Don't forget the report!", "bob@example.com")
print(email.send())

# Urgent notification -- extended send()
urgent = UrgentNotification("Server is down!")
print(urgent.send())
print(urgent.send())  # Retry
print(urgent.send())  # Another retry

print()
print("When to OVERRIDE (replace completely):")
print("  - The parent's behavior doesn't apply to the child")
print("  - Example: EmailNotification needs a completely different send()")
print()
print("When to EXTEND (use super() + add more):")
print("  - The parent's behavior is still useful, you just need more")
print("  - Example: UrgentNotification still sends, but adds retry tracking")


# ---- Common pattern: overriding __str__ ----
print()
print()
print("=== OVERRIDING __str__ (Preview) ===")
print()

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name}: ${self.price:.2f}"


class DiscountProduct(Product):
    def __init__(self, name, price, discount_pct):
        super().__init__(name, price)
        self.discount_pct = discount_pct

    @property
    def discounted_price(self):
        return self.price * (1 - self.discount_pct / 100)

    # Override __str__ to show discount info
    def __str__(self):
        original = super().__str__()
        return f"{original} --> ${self.discounted_price:.2f} ({self.discount_pct}% off!)"


laptop = Product("Laptop", 999.99)
sale_laptop = DiscountProduct("Gaming Laptop", 1499.99, 20)

print(laptop)       # Product's __str__
print(sale_laptop)  # DiscountProduct's __str__


# --- WHAT JUST HAPPENED? ---
#
# 1. METHOD OVERRIDING: a child class defines a method with the
#    SAME NAME as the parent's method. The child's version wins.
#    Dog.speak() replaces Animal.speak() for Dog objects.
#
# 2. To COMPLETELY REPLACE a parent method, just define it in the
#    child without calling super(). The parent's version is ignored.
#    EmailNotification.send() replaces Notification.send() entirely.
#
# 3. To EXTEND a parent method (keep it + add more), use super().
#    super().method() calls the parent's version, then you add
#    your own logic around it.
#    UrgentNotification.send() calls super().send() then adds retry info.
#
# 4. The RECIPE analogy: super() lets each generation keep the
#    previous recipe and add their own twist on top.
#    Grandma's recipe -> Mom adds chocolate chips -> I add sea salt.
#
# 5. Python's MRO determines which version of a method runs:
#    It checks the child first, then the parent, then grandparent, etc.


# --- KEY TAKEAWAYS ---
#
# 1. Method overriding = child redefines a method from the parent.
#    Same name, different behavior.
#
# 2. To REPLACE: just define the method in the child.
#    def speak(self):
#        return "Woof!"
#
# 3. To EXTEND: call super().method() inside your override.
#    def speak(self):
#        parent_result = super().speak()
#        return parent_result + " ...and a bark!"
#
# 4. super() is your best friend:
#    - super().__init__() -- extend the parent's constructor
#    - super().method()   -- extend any parent method
#
# 5. Every method in a child class either:
#    a) Is inherited as-is from the parent
#    b) Is overridden (replaced) by the child
#    c) Is brand new (exists only in the child)
#
# 6. Think "Is the parent's behavior still useful?"
#    YES --> extend with super()
#    NO  --> override completely


# --- TRY IT YOURSELF ---
#
# 1. Create a Shape class with a describe() method that returns
#    "I am a shape." Create Circle and Square subclasses that
#    override describe() to return "I am a circle." etc.
#
# 2. Create a Character class with an attack() method that returns
#    "{name} attacks for 10 damage." Create Warrior and Mage children:
#    - Warrior.attack() returns "{name} swings sword for 15 damage."
#    - Mage.attack() returns "{name} casts fireball for 20 damage."
#
# 3. Create a Report class with a generate() method that returns
#    ["Title", "Date", "Content"]. Create a DetailedReport that
#    EXTENDS generate() using super() to add "Charts" and "Summary".
#
# 4. Create a Greeter class with greet(name) -> "Hello, {name}!"
#    Create FormalGreeter that overrides it: "Good day, Mr./Ms. {name}."
#    Create EnthusiasticGreeter: uses super() + adds "!!!" at the end.
