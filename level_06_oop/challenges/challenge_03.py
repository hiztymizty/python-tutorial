# ============================================
# Level 6 - Challenge 3: Class vs Instance Attributes
# ============================================
# Task:
# Create a Car class with:
#   - Class attributes:
#     total_cars (tracks how many cars have been created)
#     wheels (always 4 for a car)
#   - Instance attributes:
#     make, model, year, color, mileage (starts at 0)
#   - Methods:
#     drive(miles) -- adds miles to mileage
#     describe() -- prints car info including wheels and total count
#   - Class method:
#     get_total_cars() -- returns total number of cars created
#
# Create several cars. Show that total_cars increases each time
# and that wheels is shared by all cars.
# ============================================

# YOUR CODE HERE:

# class Car:
#     total_cars = 0
#     wheels = 4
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

class Car:
    # Class attributes -- shared by ALL cars
    total_cars = 0
    wheels = 4

    def __init__(self, make, model, year, color):
        # Instance attributes -- unique to EACH car
        self.make = make
        self.model = model
        self.year = year
        self.color = color
        self.mileage = 0

        # Increment the class-level counter
        Car.total_cars += 1
        self._car_number = Car.total_cars   # Which number car is this?

    def drive(self, miles):
        if miles < 0:
            print(f"  Can't drive negative miles!")
            return
        self.mileage += miles
        print(f"  {self.make} {self.model} drove {miles} miles. "
              f"Total: {self.mileage} miles.")

    def describe(self):
        print(f"  Car #{self._car_number}: {self.year} {self.color} "
              f"{self.make} {self.model}")
        print(f"    Wheels: {self.wheels} | Mileage: {self.mileage:,}")

    @classmethod
    def get_total_cars(cls):
        return cls.total_cars


# Create cars and watch the class attribute grow
print("=== Creating Cars ===")
car1 = Car("Toyota", "Camry", 2023, "silver")
print(f"  Total cars: {Car.get_total_cars()}")

car2 = Car("Honda", "Civic", 2024, "blue")
print(f"  Total cars: {Car.get_total_cars()}")

car3 = Car("Ford", "Mustang", 2022, "red")
print(f"  Total cars: {Car.get_total_cars()}")

# All share the same class attributes
print("\n=== Class Attributes Are Shared ===")
print(f"  car1.wheels = {car1.wheels}")
print(f"  car2.wheels = {car2.wheels}")
print(f"  car3.wheels = {car3.wheels}")
print(f"  Car.wheels  = {Car.wheels}")
print("  They're all the same! (Class attribute)")

# Instance attributes are unique
print("\n=== Instance Attributes Are Unique ===")
car1.drive(150)
car2.drive(500)
car3.drive(75)

print()
for car in [car1, car2, car3]:
    car.describe()
    print()

print(f"Total cars ever created: {Car.get_total_cars()}")
