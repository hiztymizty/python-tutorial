# ============================================
# Level 6 - Challenge 1: Identify Real-World Objects
# ============================================
# Task:
# Think of 3 real-world objects. For each one, identify:
#   - At least 3 attributes (data it has)
#   - At least 3 methods (things it can do)
#
# Then create a simple class for EACH object with those
# attributes and methods. Create at least one instance
# of each class and demonstrate its methods.
#
# Example (DON'T use this one -- pick your own!):
#   Object: Microwave
#   Attributes: brand, power_watts, time_remaining
#   Methods: heat(), stop(), set_timer()
# ============================================

# YOUR CODE HERE:

# --- Object 1: ??? ---
# Attributes: ???
# Methods: ???

# class ???:
#     def __init__(self, ...):
#         ...
#
#     def ???(self):
#         ...


# --- Object 2: ??? ---


# --- Object 3: ??? ---


# --- Test your classes ---
# Create instances and call their methods to show they work.


# ============================================
# SOLUTION (try it yourself first!)
# ============================================
# Scroll down only after you've tried...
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

# --- Object 1: Alarm Clock ---
class AlarmClock:
    def __init__(self, brand, current_time, alarm_time):
        self.brand = brand
        self.current_time = current_time
        self.alarm_time = alarm_time
        self.alarm_on = False

    def set_alarm(self, time):
        self.alarm_time = time
        self.alarm_on = True
        print(f"Alarm set for {self.alarm_time}")

    def snooze(self, minutes=9):
        hours, mins = map(int, self.alarm_time.split(":"))
        mins += minutes
        if mins >= 60:
            hours += 1
            mins -= 60
        self.alarm_time = f"{hours:02d}:{mins:02d}"
        print(f"Snoozed! Next alarm at {self.alarm_time}")

    def turn_off_alarm(self):
        self.alarm_on = False
        print("Alarm turned off.")


# --- Object 2: Backpack ---
class Backpack:
    def __init__(self, color, max_items):
        self.color = color
        self.max_items = max_items
        self.items = []

    def add_item(self, item):
        if len(self.items) >= self.max_items:
            print(f"Backpack is full! Can't add '{item}'.")
        else:
            self.items.append(item)
            print(f"Added '{item}' to backpack.")

    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
            print(f"Removed '{item}' from backpack.")
        else:
            print(f"'{item}' not found in backpack!")

    def show_contents(self):
        if not self.items:
            print("Backpack is empty.")
        else:
            print(f"{self.color} backpack contains: {', '.join(self.items)}")


# --- Object 3: Coffee Machine ---
class CoffeeMachine:
    def __init__(self, brand, water_level, beans_level):
        self.brand = brand
        self.water_level = water_level      # 0-100%
        self.beans_level = beans_level      # 0-100%
        self.is_on = False

    def power_on(self):
        self.is_on = True
        print(f"{self.brand} coffee machine is warming up...")

    def brew(self, cup_size="medium"):
        if not self.is_on:
            print("Turn on the machine first!")
            return
        if self.water_level < 10 or self.beans_level < 10:
            print("Refill water or beans!")
            return
        self.water_level -= 15
        self.beans_level -= 10
        print(f"Brewing a {cup_size} coffee... Done!")

    def check_status(self):
        state = "ON" if self.is_on else "OFF"
        print(f"{self.brand} [{state}] Water: {self.water_level}% | Beans: {self.beans_level}%")


# --- Test all three ---
print("=== Alarm Clock ===")
clock = AlarmClock("Casio", "07:30", "08:00")
clock.set_alarm("06:30")
clock.snooze()
clock.turn_off_alarm()

print("\n=== Backpack ===")
bag = Backpack("blue", 3)
bag.add_item("laptop")
bag.add_item("notebook")
bag.add_item("water bottle")
bag.add_item("umbrella")   # Full!
bag.show_contents()
bag.remove_item("notebook")
bag.show_contents()

print("\n=== Coffee Machine ===")
brewer = CoffeeMachine("DeLonghi", 80, 70)
brewer.brew()               # Not on yet!
brewer.power_on()
brewer.brew("large")
brewer.check_status()
