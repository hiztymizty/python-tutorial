# ============================================
# Level 6 - Lesson 10: Composition
# ============================================
# Real-life analogy: LEGO bricks.
# You don't inherit a spaceship from a single "SpaceshipBlock."
# You BUILD a spaceship by combining smaller bricks: cockpit,
# wings, thrusters, landing gear. Each brick is its own thing,
# and together they make something amazing.
#
# That's composition: building complex objects by combining
# simpler objects. A Car HAS an Engine, HAS Wheels, HAS a
# Stereo. The Car is composed OF these parts.
#
# Inheritance = "IS A" relationship (Dog IS AN Animal)
# Composition = "HAS A" relationship (Car HAS AN Engine)
#
# What you'll learn:
# - What composition is and why it matters
# - "Has a" vs "Is a" relationships
# - Building complex objects from simpler ones
# - When to use composition vs inheritance
# - Practical example: School system
# ============================================


# --- THE CODE ---

# ---- Basic composition: Car has an Engine ----
print("=== BASIC COMPOSITION ===")
print()

# The Engine is its OWN class -- it exists independently.
class Engine:
    def __init__(self, horsepower, fuel_type):
        self.horsepower = horsepower
        self.fuel_type = fuel_type
        self.is_running = False

    def start(self):
        self.is_running = True
        return f"Engine started ({self.horsepower}hp, {self.fuel_type})"

    def stop(self):
        self.is_running = False
        return "Engine stopped."

    def __str__(self):
        status = "running" if self.is_running else "off"
        return f"{self.horsepower}hp {self.fuel_type} engine ({status})"


# The Car CONTAINS an Engine. It doesn't inherit from Engine.
# A Car HAS AN Engine (composition), not IS AN Engine (inheritance).
class Car:
    def __init__(self, make, model, engine):
        self.make = make
        self.model = model
        self.engine = engine    # Composition! Car HAS an Engine.
        self.speed = 0

    def start(self):
        result = self.engine.start()   # Delegate to the engine
        return f"{self.make} {self.model}: {result}"

    def drive(self):
        if not self.engine.is_running:
            return "Start the engine first!"
        self.speed = 60
        return f"{self.make} {self.model} is driving at {self.speed} mph."

    def stop(self):
        self.speed = 0
        result = self.engine.stop()
        return f"{self.make} {self.model}: {result}"

    def __str__(self):
        return f"{self.make} {self.model} with {self.engine}"


# Create an engine, then give it to a car
v8 = Engine(450, "gasoline")
mustang = Car("Ford", "Mustang", v8)

print(mustang)
print(mustang.start())
print(mustang.drive())
print(mustang.stop())

print()

# Different engine, different car -- same Car class!
electric_motor = Engine(300, "electric")
tesla = Car("Tesla", "Model 3", electric_motor)

print(tesla)
print(tesla.start())
print(tesla.drive())


# ---- Why not inheritance here? ----
print()
print()
print("=== WHY NOT INHERITANCE? ===")
print()

# Ask yourself: "Is a Car an Engine?" NO!
# A Car HAS an Engine. That's composition.
#
# Inheritance would be WRONG here:
#   class Car(Engine):  # BAD! A Car is NOT an Engine!
#
# Use this test:
#   "Is a [Child] a [Parent]?"  --> Inheritance
#   "Does a [Container] have a [Part]?" --> Composition
#
# IS A:                      HAS A:
#   Dog IS AN Animal           Car HAS AN Engine
#   Student IS A Person        School HAS Students
#   Square IS A Shape          Computer HAS a CPU
#   ElectricCar IS A Car       Playlist HAS Songs

print("IS A (Inheritance):          HAS A (Composition):")
print("  Dog IS AN Animal             Car HAS AN Engine")
print("  Student IS A Person          School HAS Students")
print("  Square IS A Shape            Computer HAS a CPU")
print("  ElectricCar IS A Car         Playlist HAS Songs")
print("  Manager IS AN Employee       Team HAS Members")


# ---- Composition with multiple parts ----
print()
print()
print("=== COMPOSITION WITH MULTIPLE PARTS ===")
print()

# A Computer is made of many parts. Each part is its own class.

class CPU:
    def __init__(self, brand, cores, speed_ghz):
        self.brand = brand
        self.cores = cores
        self.speed_ghz = speed_ghz

    def process(self, task):
        return f"CPU ({self.brand} {self.cores}-core @ {self.speed_ghz}GHz) processing: {task}"

    def __str__(self):
        return f"{self.brand} {self.cores}-core @ {self.speed_ghz}GHz"


class RAM:
    def __init__(self, size_gb, speed_mhz):
        self.size_gb = size_gb
        self.speed_mhz = speed_mhz
        self.used_gb = 0

    def allocate(self, gb):
        if self.used_gb + gb > self.size_gb:
            return f"Not enough RAM! ({self.size_gb - self.used_gb}GB free)"
        self.used_gb += gb
        return f"Allocated {gb}GB RAM ({self.size_gb - self.used_gb}GB free)"

    def __str__(self):
        return f"{self.size_gb}GB RAM @ {self.speed_mhz}MHz"


class Storage:
    def __init__(self, size_gb, storage_type="SSD"):
        self.size_gb = size_gb
        self.storage_type = storage_type
        self.used_gb = 0
        self.files = {}

    def save_file(self, name, size_mb):
        size_gb = size_mb / 1024
        if self.used_gb + size_gb > self.size_gb:
            return f"Not enough storage!"
        self.files[name] = size_mb
        self.used_gb += size_gb
        return f"Saved '{name}' ({size_mb}MB)"

    def __str__(self):
        return f"{self.size_gb}GB {self.storage_type}"


class Computer:
    """A Computer is COMPOSED of CPU, RAM, and Storage."""

    def __init__(self, name, cpu, ram, storage):
        self.name = name
        self.cpu = cpu          # HAS a CPU
        self.ram = ram          # HAS RAM
        self.storage = storage  # HAS Storage

    def run_program(self, program, ram_needed):
        print(f"\n  Running '{program}' on {self.name}:")
        print(f"    {self.ram.allocate(ram_needed)}")
        print(f"    {self.cpu.process(program)}")

    def save_file(self, name, size_mb):
        print(f"  {self.storage.save_file(name, size_mb)}")

    def specs(self):
        print(f"\n  === {self.name} Specs ===")
        print(f"  CPU:     {self.cpu}")
        print(f"  RAM:     {self.ram}")
        print(f"  Storage: {self.storage}")

    def __str__(self):
        return f"{self.name} ({self.cpu}, {self.ram}, {self.storage})"


# Build a computer from parts!
my_cpu = CPU("Intel i7", 8, 3.6)
my_ram = RAM(16, 3200)
my_ssd = Storage(512, "SSD")

my_pc = Computer("Gaming PC", my_cpu, my_ram, my_ssd)
my_pc.specs()
my_pc.run_program("Python", 2)
my_pc.run_program("Video Editor", 8)
my_pc.save_file("project.py", 50)
my_pc.save_file("movie.mp4", 4096)

print()
print(f"Computer: {my_pc}")

# Build a DIFFERENT computer with different parts
budget_pc = Computer(
    "Budget PC",
    CPU("AMD Ryzen 3", 4, 3.5),
    RAM(8, 2666),
    Storage(256, "SSD")
)
budget_pc.specs()


# ---- Composition with collections (lists of objects) ----
print()
print()
print("=== COMPOSITION WITH COLLECTIONS ===")
print()

# Often composition means having a LIST of objects.
# A Playlist HAS many Songs. A Team HAS many Players.

class Song:
    def __init__(self, title, artist, duration_sec):
        self.title = title
        self.artist = artist
        self.duration_sec = duration_sec

    def __str__(self):
        minutes = self.duration_sec // 60
        seconds = self.duration_sec % 60
        return f"{self.title} - {self.artist} ({minutes}:{seconds:02d})"

    def __repr__(self):
        return f"Song('{self.title}', '{self.artist}', {self.duration_sec})"


class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []   # HAS a list of Songs

    def add_song(self, song):
        self.songs.append(song)

    def remove_song(self, title):
        self.songs = [s for s in self.songs if s.title != title]

    def total_duration(self):
        total = sum(s.duration_sec for s in self.songs)
        minutes = total // 60
        seconds = total % 60
        return f"{minutes}:{seconds:02d}"

    def show(self):
        print(f"\n  Playlist: {self.name} ({len(self.songs)} songs, {self.total_duration()})")
        for i, song in enumerate(self.songs, 1):
            print(f"    {i}. {song}")

    def __len__(self):
        return len(self.songs)

    def __str__(self):
        return f"Playlist '{self.name}' ({len(self)} songs)"


# Create songs (independent objects)
songs = [
    Song("Bohemian Rhapsody", "Queen", 355),
    Song("Hotel California", "Eagles", 391),
    Song("Stairway to Heaven", "Led Zeppelin", 482),
    Song("Imagine", "John Lennon", 183),
    Song("Smells Like Teen Spirit", "Nirvana", 301),
]

# Create a playlist and add songs to it (composition)
rock = Playlist("Classic Rock")
for song in songs:
    rock.add_song(song)

rock.show()
print(f"\n  Total duration: {rock.total_duration()}")


# ---- Practical example: School system ----
print()
print()
print("=== PRACTICAL: SCHOOL SYSTEM ===")
print()

class Student:
    def __init__(self, name, student_id, grade):
        self.name = name
        self.student_id = student_id
        self.grade = grade
        self.courses = []

    def enroll(self, course_name):
        self.courses.append(course_name)

    def __str__(self):
        return f"{self.name} (ID: {self.student_id}, Grade: {self.grade})"

    def __repr__(self):
        return f"Student('{self.name}', '{self.student_id}', {self.grade})"


class Teacher:
    def __init__(self, name, subject, years_experience):
        self.name = name
        self.subject = subject
        self.years_experience = years_experience

    def __str__(self):
        return f"Mr./Ms. {self.name} ({self.subject}, {self.years_experience}yr exp)"


class Classroom:
    def __init__(self, room_number, capacity):
        self.room_number = room_number
        self.capacity = capacity

    def __str__(self):
        return f"Room {self.room_number} (capacity: {self.capacity})"


class Course:
    """A Course HAS a Teacher and HAS Students."""

    def __init__(self, name, teacher, classroom):
        self.name = name
        self.teacher = teacher          # HAS a Teacher
        self.classroom = classroom      # HAS a Classroom
        self.students = []              # HAS Students

    def enroll_student(self, student):
        if len(self.students) >= self.classroom.capacity:
            return f"  Course full! Can't enroll {student.name}."
        self.students.append(student)
        student.enroll(self.name)
        return f"  {student.name} enrolled in {self.name}."

    def show_roster(self):
        print(f"\n  Course: {self.name}")
        print(f"  Teacher: {self.teacher}")
        print(f"  Room: {self.classroom}")
        print(f"  Students ({len(self.students)}/{self.classroom.capacity}):")
        for student in self.students:
            print(f"    - {student}")


class School:
    """A School HAS Courses, Teachers, Students, and Classrooms."""

    def __init__(self, name):
        self.name = name
        self.courses = []       # HAS Courses
        self.teachers = []      # HAS Teachers
        self.students = []      # HAS Students

    def add_teacher(self, teacher):
        self.teachers.append(teacher)

    def add_student(self, student):
        self.students.append(student)

    def add_course(self, course):
        self.courses.append(course)

    def show_summary(self):
        print(f"\n  === {self.name} ===")
        print(f"  Teachers: {len(self.teachers)}")
        print(f"  Students: {len(self.students)}")
        print(f"  Courses: {len(self.courses)}")
        for course in self.courses:
            print(f"    - {course.name} ({course.teacher.name}) "
                  f"[{len(course.students)} students]")


# Build the school piece by piece (like LEGO!)

# Create teachers
mr_smith = Teacher("Smith", "Math", 15)
ms_jones = Teacher("Jones", "Science", 8)
mr_park = Teacher("Park", "English", 12)

# Create classrooms
room101 = Classroom("101", 3)  # Small room for demo
room102 = Classroom("102", 3)

# Create students
students = [
    Student("Alice", "S001", 10),
    Student("Bob", "S002", 10),
    Student("Carol", "S003", 10),
    Student("Dave", "S004", 11),
    Student("Eve", "S005", 11),
]

# Create courses (composed of teacher + classroom)
math_101 = Course("Math 101", mr_smith, room101)
science_101 = Course("Science 101", ms_jones, room101)
english_101 = Course("English 101", mr_park, room102)

# Build the school
school = School("Greenfield High")

# Add everything to the school
for teacher in [mr_smith, ms_jones, mr_park]:
    school.add_teacher(teacher)

for student in students:
    school.add_student(student)

for course in [math_101, science_101, english_101]:
    school.add_course(course)

# Enroll students in courses
print(math_101.enroll_student(students[0]))   # Alice -> Math
print(math_101.enroll_student(students[1]))   # Bob -> Math
print(math_101.enroll_student(students[2]))   # Carol -> Math
print(math_101.enroll_student(students[3]))   # Dave -> Math (full!)

print(science_101.enroll_student(students[0]))  # Alice -> Science
print(science_101.enroll_student(students[3]))  # Dave -> Science

print(english_101.enroll_student(students[1]))  # Bob -> English
print(english_101.enroll_student(students[4]))  # Eve -> English

# Show everything
math_101.show_roster()
science_101.show_roster()
school.show_summary()


# ---- Composition vs Inheritance: decision guide ----
print()
print()
print("=== WHEN TO USE WHICH? ===")
print()

print("Use INHERITANCE when:")
print("  - There's a clear 'IS A' relationship")
print("  - The child genuinely IS a specialized version of the parent")
print("  - Example: Dog IS AN Animal, ElectricCar IS A Car")
print()
print("Use COMPOSITION when:")
print("  - There's a 'HAS A' relationship")
print("  - You're building something FROM parts")
print("  - You want more flexibility (swap parts at runtime)")
print("  - Example: Car HAS AN Engine, School HAS Teachers")
print()
print("General rule: PREFER composition over inheritance.")
print("  Composition is more flexible and easier to change.")
print("  Use inheritance only when 'IS A' truly makes sense.")
print()
print("You can also COMBINE them:")
print("  class ElectricCar(Car):   # Inheritance (IS A Car)")
print("      def __init__(self):")
print("          self.battery = Battery(...)  # Composition (HAS A Battery)")


# --- WHAT JUST HAPPENED? ---
#
# 1. COMPOSITION means one object CONTAINS another object.
#    A Car HAS an Engine. A School HAS Teachers and Students.
#    The contained object is stored as an attribute.
#
# 2. We build COMPLEX objects from SIMPLE parts.
#    Computer = CPU + RAM + Storage. Just like LEGO bricks.
#    Each part is its own class with its own logic.
#
# 3. The containing object DELEGATES to its parts.
#    car.start() calls self.engine.start() internally.
#    The car doesn't know HOW the engine works -- it just asks.
#
# 4. Composition with COLLECTIONS (lists) is very common.
#    A Playlist HAS a list of Songs.
#    A Course HAS a list of Students.
#    A School HAS lists of everything.
#
# 5. Composition is more FLEXIBLE than inheritance.
#    You can swap an engine at runtime. You can't swap a parent class.
#    You can mix and match parts however you want.


# --- KEY TAKEAWAYS ---
#
# 1. Inheritance = "IS A" (Dog IS AN Animal)
#    Composition = "HAS A" (Car HAS AN Engine)
#
# 2. With composition, objects CONTAIN other objects as attributes.
#    self.engine = engine  # This is composition
#
# 3. Each part is an independent, reusable class.
#    Engine works on its own. CPU works on its own.
#    They don't need to know about Car or Computer.
#
# 4. Delegation: the container calls methods on its parts.
#    car.start() --> self.engine.start()
#
# 5. Collections are composition too.
#    self.students = []  means "this object HAS students"
#
# 6. Prefer composition over inheritance. It's more flexible.
#    Use inheritance only for genuine "IS A" relationships.
#
# 7. You can combine BOTH: inherit a base class AND compose
#    with parts. ElectricCar IS A Car and HAS A Battery.


# --- TRY IT YOURSELF ---
#
# 1. Create an Address class (street, city, state, zip_code).
#    Create a Person class that HAS an Address.
#    Create a few people with different addresses.
#
# 2. Create a Deck of Cards:
#    - Card class (suit, rank) with __str__
#    - Deck class that HAS 52 Card objects
#    - Add shuffle() and draw() methods to Deck
#    Hint: suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
#
# 3. Create a Restaurant system:
#    - MenuItem class (name, price)
#    - Menu class (HAS a list of MenuItems)
#    - Order class (HAS a list of MenuItems selected)
#    - Restaurant class (HAS a Menu and a list of Orders)
#
# 4. Think about a social media post. What objects would it
#    be composed of? (Author, Comments, Likes, Media, etc.)
#    Sketch out the classes and their relationships.
