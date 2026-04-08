# ============================================
# Level 6 - Challenge 10: Computer with Composition
# ============================================
# Task:
# Build a Computer class using COMPOSITION:
#   - CPU class: brand, cores, speed_ghz
#     * process(task) method
#   - RAM class: size_gb
#     * allocate(gb), free(gb) methods
#   - Storage class: size_gb, storage_type ("SSD" or "HDD")
#     * save_file(name, size_mb), delete_file(name) methods
#     * list_files() method
#
#   - Computer class: HAS a CPU, HAS RAM, HAS Storage
#     * boot(), shutdown()
#     * run_program(name, ram_needed)
#     * save_file(name, size_mb)
#     * system_info() -- shows all specs
#
# Build at least 2 different computers with different specs.
# ============================================

# YOUR CODE HERE:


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

class CPU:
    def __init__(self, brand, model, cores, speed_ghz):
        self.brand = brand
        self.model = model
        self.cores = cores
        self.speed_ghz = speed_ghz

    def process(self, task):
        return (f"CPU [{self.brand} {self.model}] "
                f"({self.cores} cores @ {self.speed_ghz}GHz): "
                f"Processing '{task}'...")

    def __str__(self):
        return f"{self.brand} {self.model} ({self.cores} cores, {self.speed_ghz}GHz)"


class RAM:
    def __init__(self, size_gb, speed_mhz=3200):
        self.size_gb = size_gb
        self.speed_mhz = speed_mhz
        self.used_gb = 0

    def allocate(self, gb):
        if self.used_gb + gb > self.size_gb:
            free = self.size_gb - self.used_gb
            return False, f"Not enough RAM! Need {gb}GB, only {free:.1f}GB free."
        self.used_gb += gb
        free = self.size_gb - self.used_gb
        return True, f"Allocated {gb}GB RAM. ({free:.1f}GB free)"

    def free(self, gb):
        self.used_gb = max(0, self.used_gb - gb)
        free = self.size_gb - self.used_gb
        return f"Freed {gb}GB RAM. ({free:.1f}GB free)"

    def __str__(self):
        return f"{self.size_gb}GB DDR4 @ {self.speed_mhz}MHz"


class Storage:
    def __init__(self, size_gb, storage_type="SSD"):
        self.size_gb = size_gb
        self.storage_type = storage_type
        self.used_gb = 0
        self.files = {}  # name: size_mb

    def save_file(self, name, size_mb):
        size_gb = size_mb / 1024
        if self.used_gb + size_gb > self.size_gb:
            free_gb = self.size_gb - self.used_gb
            return False, f"Not enough storage! Need {size_gb:.2f}GB, only {free_gb:.1f}GB free."
        self.files[name] = size_mb
        self.used_gb += size_gb
        return True, f"Saved '{name}' ({size_mb}MB)"

    def delete_file(self, name):
        if name in self.files:
            size_mb = self.files.pop(name)
            self.used_gb -= size_mb / 1024
            return True, f"Deleted '{name}' (freed {size_mb}MB)"
        return False, f"File '{name}' not found!"

    def list_files(self):
        if not self.files:
            return "  (no files)"
        lines = []
        for name, size in self.files.items():
            lines.append(f"    {name} ({size}MB)")
        return "\n".join(lines)

    def __str__(self):
        free = self.size_gb - self.used_gb
        return f"{self.size_gb}GB {self.storage_type} ({free:.1f}GB free)"


class Computer:
    """A Computer is COMPOSED of CPU, RAM, and Storage."""

    def __init__(self, name, cpu, ram, storage):
        self.name = name
        self.cpu = cpu            # HAS a CPU
        self.ram = ram            # HAS RAM
        self.storage = storage    # HAS Storage
        self.is_on = False
        self.running_programs = {}  # name: ram_used

    def boot(self):
        if self.is_on:
            return f"  {self.name} is already running!"
        self.is_on = True
        # OS takes some RAM
        self.ram.allocate(2)
        self.running_programs["System"] = 2
        return f"  {self.name} is booting up... Ready!"

    def shutdown(self):
        if not self.is_on:
            return f"  {self.name} is already off!"
        # Free all RAM
        for prog, ram_used in self.running_programs.items():
            self.ram.free(ram_used)
        self.running_programs.clear()
        self.is_on = False
        return f"  {self.name} is shutting down... Goodbye!"

    def run_program(self, name, ram_needed):
        if not self.is_on:
            return f"  Turn on the computer first!"
        success, msg = self.ram.allocate(ram_needed)
        if not success:
            return f"  Can't run '{name}': {msg}"
        self.running_programs[name] = ram_needed
        process_msg = self.cpu.process(name)
        return f"  {process_msg}\n    {msg}"

    def close_program(self, name):
        if name not in self.running_programs:
            return f"  '{name}' is not running!"
        ram_used = self.running_programs.pop(name)
        msg = self.ram.free(ram_used)
        return f"  Closed '{name}'. {msg}"

    def save_file(self, name, size_mb):
        if not self.is_on:
            return f"  Turn on the computer first!"
        success, msg = self.storage.save_file(name, size_mb)
        return f"  {msg}"

    def system_info(self):
        status = "ON" if self.is_on else "OFF"
        print(f"\n  ==============================")
        print(f"  {self.name} [{status}]")
        print(f"  ==============================")
        print(f"  CPU:     {self.cpu}")
        print(f"  RAM:     {self.ram} (used: {self.ram.used_gb:.1f}GB)")
        print(f"  Storage: {self.storage}")
        if self.running_programs:
            print(f"  Running: {', '.join(self.running_programs.keys())}")
        if self.storage.files:
            print(f"  Files:")
            print(self.storage.list_files())
        print(f"  ==============================")


# --- Build Computer 1: Gaming PC ---
print("=== Building Gaming PC ===")
gaming_pc = Computer(
    "Gaming Beast",
    CPU("Intel", "i9-14900K", 24, 5.8),
    RAM(32, 3600),
    Storage(1000, "NVMe SSD")
)

print(gaming_pc.boot())
gaming_pc.system_info()

print("\n=== Using Gaming PC ===")
print(gaming_pc.run_program("Chrome", 4))
print(gaming_pc.run_program("Cyberpunk 2077", 16))
print(gaming_pc.save_file("screenshot.png", 5))
print(gaming_pc.save_file("save_game.dat", 250))
gaming_pc.system_info()

print(gaming_pc.close_program("Chrome"))
gaming_pc.system_info()

# --- Build Computer 2: Budget Laptop ---
print("\n\n=== Building Budget Laptop ===")
laptop = Computer(
    "Student Laptop",
    CPU("AMD", "Ryzen 3 5300U", 4, 3.8),
    RAM(8, 3200),
    Storage(256, "SSD")
)

print(laptop.boot())
print(laptop.run_program("Word", 1))
print(laptop.run_program("Browser", 3))
print(laptop.run_program("Video Editor", 6))  # Might fail!
print(laptop.save_file("essay.docx", 2))
laptop.system_info()

print("\n" + laptop.shutdown())
