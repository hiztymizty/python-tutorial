# ============================================
# Level 7 - Challenge 8: Fibonacci Generator
# ============================================
# MISSION: Create a generator that produces Fibonacci numbers.
#
# The Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...
# Each number is the sum of the two before it.
#
# Instructions:
# 1. Write a generator function fibonacci() that yields Fibonacci numbers
# 2. It should be infinite (no limit) — the caller decides when to stop
# 3. Use next() to get individual values
# 4. Use a for loop with a counter to get the first N values
# 5. BONUS: Write fibonacci_up_to(limit) that stops at a maximum value
# ============================================

import sys

# ============================================
# YOUR CODE HERE
# ============================================

# Hint 1: Start with a=0, b=1, then yield a, then update: a, b = b, a + b
# Hint 2: Use "while True:" for an infinite generator
# Hint 3: Use itertools.islice or a manual counter to limit output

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

def fibonacci():
    """Infinite Fibonacci generator."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def fibonacci_up_to(limit):
    """Fibonacci generator that stops when values exceed limit."""
    a, b = 0, 1
    while a <= limit:
        yield a
        a, b = b, a + b


# --- TEST IT ---
print("=" * 50)
print("Testing Fibonacci Generator")
print("=" * 50)

# Test 1: Get first 15 values using next()
print("\n--- First 15 Fibonacci numbers (using next()) ---")
fib = fibonacci()
first_15 = [next(fib) for _ in range(15)]
print(f"  {first_15}")
# [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377]

# Test 2: Fibonacci up to 100
print("\n--- Fibonacci numbers up to 100 ---")
fib_100 = list(fibonacci_up_to(100))
print(f"  {fib_100}")
# [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]

# Test 3: Sum of first 20 Fibonacci numbers
print("\n--- Sum of first 20 Fibonacci numbers ---")
fib = fibonacci()
first_20 = [next(fib) for _ in range(20)]
print(f"  Numbers: {first_20}")
print(f"  Sum: {sum(first_20)}")

# Test 4: Memory efficiency
print("\n--- Memory comparison ---")
# Generator: constant memory
fib_gen = fibonacci()
gen_size = sys.getsizeof(fib_gen)

# List: grows with size
fib_list = list(fibonacci_up_to(1_000_000))
list_size = sys.getsizeof(fib_list)

print(f"  Generator size: {gen_size} bytes (constant)")
print(f"  List of {len(fib_list)} Fibonacci numbers: {list_size:,} bytes")

# Test 5: Find first Fibonacci number above 1000
print("\n--- First Fibonacci number above 1000 ---")
fib = fibonacci()
result = next(n for n in fib if n > 1000)
print(f"  {result}")   # 1597

# Test 6: Fibonacci ratios approach the Golden Ratio
print("\n--- Fibonacci ratios (approaching Golden Ratio 1.618...) ---")
fib = fibonacci()
prev = next(fib)   # 0
curr = next(fib)   # 1
for _ in range(10):
    prev = curr
    curr = next(fib)
    if prev != 0:
        ratio = curr / prev
        print(f"  {curr:6d} / {prev:5d} = {ratio:.10f}")

print(f"\n  Golden Ratio  = {(1 + 5**0.5) / 2:.10f}")

print("\n" + "=" * 50)
print("Challenge complete!")
print("=" * 50)
