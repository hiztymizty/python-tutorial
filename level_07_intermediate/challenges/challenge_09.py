# ============================================
# Level 7 - Challenge 9: Write a Timing Decorator
# ============================================
# MISSION: Create a decorator that measures how long a function
#          takes to execute.
#
# Instructions:
# 1. Write a @timer decorator that:
#    - Records the start time before the function runs
#    - Records the end time after it finishes
#    - Prints the elapsed time
#    - Returns the original function's result
#    - Uses @functools.wraps to preserve function identity
# 2. BONUS: Make it configurable — @timer(label="Custom label")
# 3. BONUS: Create a @count_calls decorator that tracks how many
#    times a function has been called
# ============================================

import time
from functools import wraps

# ============================================
# YOUR CODE HERE
# ============================================

# Hint 1: Use time.perf_counter() for precise timing
# Hint 2: Don't forget *args and **kwargs in the wrapper
# Hint 3: For the configurable version, you need 3 layers of functions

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

# --- Basic Timer Decorator ---

def timer(func):
    """Measure execution time of a function."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        elapsed = end - start
        print(f"  [{func.__name__}] took {elapsed:.6f} seconds")
        return result
    return wrapper


# --- Configurable Timer Decorator ---

def timer_labeled(label=None):
    """Measure execution time with a custom label."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            display_name = label or func.__name__
            start = time.perf_counter()
            result = func(*args, **kwargs)
            end = time.perf_counter()
            elapsed = end - start
            if elapsed < 0.001:
                print(f"  [{display_name}] took {elapsed * 1_000_000:.1f} microseconds")
            elif elapsed < 1:
                print(f"  [{display_name}] took {elapsed * 1_000:.2f} milliseconds")
            else:
                print(f"  [{display_name}] took {elapsed:.3f} seconds")
            return result
        return wrapper
    return decorator


# --- Call Counter Decorator ---

def count_calls(func):
    """Count how many times a function is called."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        print(f"  [{func.__name__}] called {wrapper.call_count} time(s)")
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


# --- TEST IT ---
print("=" * 50)
print("Testing Timer Decorator")
print("=" * 50)

# Test 1: Basic timer
print("\n--- Test 1: Basic timer ---")

@timer
def calculate_sum(n):
    """Sum numbers from 1 to n."""
    return sum(range(1, n + 1))

result = calculate_sum(1_000_000)
print(f"  Sum: {result:,}")

# Test 2: Timer with different operations
print("\n--- Test 2: Compare operations ---")

@timer
def list_comprehension_test(n):
    return [x ** 2 for x in range(n)]

@timer
def map_test(n):
    return list(map(lambda x: x ** 2, range(n)))

@timer
def loop_test(n):
    result = []
    for x in range(n):
        result.append(x ** 2)
    return result

n = 100_000
list_comprehension_test(n)
map_test(n)
loop_test(n)

# Test 3: Configurable timer
print("\n--- Test 3: Configurable timer ---")

@timer_labeled(label="Sort Algorithm")
def sort_numbers(numbers):
    return sorted(numbers)

import random
data = [random.randint(1, 10000) for _ in range(100_000)]
sort_numbers(data)

@timer_labeled()  # No label — uses function name
def quick_task():
    return sum(range(1000))

quick_task()

# Test 4: Call counter
print("\n--- Test 4: Call counter ---")

@count_calls
def greet(name):
    return f"Hello, {name}!"

greet("Alice")
greet("Bob")
greet("Charlie")
print(f"  Total calls: {greet.call_count}")

# Test 5: Verify @wraps preserves identity
print("\n--- Test 5: Function identity preserved ---")
print(f"  calculate_sum.__name__ = '{calculate_sum.__name__}'")
print(f"  calculate_sum.__doc__  = '{calculate_sum.__doc__}'")

# Test 6: Stack timer and counter
print("\n--- Test 6: Stacked decorators ---")

@count_calls
@timer
def fibonacci(n):
    """Calculate nth Fibonacci number recursively."""
    if n < 2:
        return n
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

fibonacci(100)
fibonacci(1000)
fibonacci(10000)

print("\n" + "=" * 50)
print("Challenge complete!")
print("=" * 50)
