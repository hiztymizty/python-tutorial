# ============================================
# Level 8 - Lesson 9: Async Basics
# ============================================
# Real-life analogy: Imagine you're at a FOOD COURT. The
# synchronous (normal) way is to order at one restaurant, WAIT
# for your food, THEN go to the next restaurant, wait again,
# then the next. You spend most of your time just standing around
# waiting.
#
# The asynchronous way: you order at restaurant 1, and WHILE they
# cook, you walk to restaurant 2 and order there, THEN to
# restaurant 3. When food is ready at any restaurant, you pick it
# up. You placed all 3 orders in seconds and collect the food as
# it's ready. Much faster!
#
# Async programming is the same idea. Instead of waiting for slow
# operations (network requests, file reads, database queries),
# your program starts the operation and moves on to other work
# while waiting.
#
# What you'll learn:
# - What asynchronous programming is
# - async def and await keywords
# - asyncio.run() to start async code
# - asyncio.gather() to run tasks in parallel
# - When to use async (and when NOT to)
# ============================================


# --- THE CODE ---

import asyncio
import time


# ---- Step 1: Synchronous vs Asynchronous ----
print("=" * 55)
print("1. Synchronous vs Asynchronous")
print("=" * 55)
print("""
SYNCHRONOUS (normal Python):
  Task 1 starts... finishes.
  Task 2 starts... finishes.
  Task 3 starts... finishes.
  Total time: sum of all tasks.

ASYNCHRONOUS:
  Task 1 starts...
  Task 2 starts... (while task 1 is waiting)
  Task 3 starts... (while tasks 1 & 2 are waiting)
  All finish around the same time!
  Total time: roughly the time of the SLOWEST task.

When does this help?
  - Waiting for a web response (network I/O)
  - Reading/writing files (disk I/O)
  - Querying a database (network I/O)

When does this NOT help?
  - Math-heavy calculations (CPU-bound work)
  - The tasks are instant and don't wait for anything
""")


# ---- Step 2: The Problem with Synchronous Code ----
print("=" * 55)
print("2. The Synchronous Problem (Demo)")
print("=" * 55)

def cook_burger():
    """Simulates cooking a burger (takes 3 seconds)."""
    print("  Burger: Starting to cook...")
    time.sleep(3)    # Pretend this takes 3 seconds
    print("  Burger: Done!")
    return "Burger"

def cook_fries():
    """Simulates cooking fries (takes 2 seconds)."""
    print("  Fries: Starting to cook...")
    time.sleep(2)
    print("  Fries: Done!")
    return "Fries"

def pour_drink():
    """Simulates pouring a drink (takes 1 second)."""
    print("  Drink: Starting to pour...")
    time.sleep(1)
    print("  Drink: Done!")
    return "Drink"

# Synchronous: do one at a time
print("--- Synchronous (one at a time) ---")
start = time.time()

burger = cook_burger()     # Wait 3 seconds
fries = cook_fries()       # Wait 2 more seconds
drink = pour_drink()       # Wait 1 more second

sync_time = time.time() - start
print(f"\nOrder ready: {burger}, {fries}, {drink}")
print(f"Total time: {sync_time:.1f} seconds (3+2+1 = 6 seconds)")
print()

# That took ~6 seconds because we waited for EACH one to finish
# before starting the next. In a real kitchen, you'd cook them
# all at the same time!


# ---- Step 3: async def and await ----
print("=" * 55)
print("3. async def and await -- The Key Concepts")
print("=" * 55)
print("""
Two new keywords:

  async def -- Declares an asynchronous function (a "coroutine").
               It CAN use 'await' to pause and let other tasks run.

  await     -- Pauses this function and lets other tasks work.
               When the awaited thing is done, this function resumes.

Think of it like:
  async def = "I'm a function that might need to wait for things"
  await     = "I'm waiting for this -- go do other stuff meanwhile"
""")

# Here are the same functions, but async:

async def async_cook_burger():
    """Async version: simulates cooking a burger."""
    print("  Burger: Starting to cook...")
    await asyncio.sleep(3)    # asyncio.sleep instead of time.sleep!
    print("  Burger: Done!")
    return "Burger"

async def async_cook_fries():
    """Async version: simulates cooking fries."""
    print("  Fries: Starting to cook...")
    await asyncio.sleep(2)
    print("  Fries: Done!")
    return "Fries"

async def async_pour_drink():
    """Async version: simulates pouring a drink."""
    print("  Drink: Starting to pour...")
    await asyncio.sleep(1)
    print("  Drink: Done!")
    return "Drink"

# Line-by-line:
# async def async_cook_burger():
#   -- "async def" makes this a coroutine (async function)
# await asyncio.sleep(3)
#   -- "await" pauses this function for 3 seconds
#   -- DURING those 3 seconds, other async tasks can run!
#   -- We use asyncio.sleep (not time.sleep) because time.sleep
#      is blocking -- it freezes EVERYTHING, even other async tasks.


# ---- Step 4: asyncio.run() -- Starting Async Code ----
print("=" * 55)
print("4. asyncio.run() -- Running Async Functions")
print("=" * 55)

# You can't just call an async function directly:
result = async_cook_burger()   # This returns a coroutine object, not "Burger"!
print(f"Direct call returns: {result}")
print(f"Type: {type(result)}")
result.close()   # Clean up the unawaited coroutine
print()

# You need asyncio.run() to actually execute it:
print("--- Using asyncio.run() ---")

async def make_one_burger():
    """Make a single burger asynchronously."""
    burger = await async_cook_burger()
    print(f"  Got: {burger}")

asyncio.run(make_one_burger())
print()

# Line-by-line:
# asyncio.run(coroutine)
#   -- This is the ENTRY POINT for async code.
#   -- It creates an event loop, runs the coroutine, and cleans up.
#   -- You typically call this ONCE at the top level of your program.


# ---- Step 5: asyncio.gather() -- Running Tasks in Parallel ----
print("=" * 55)
print("5. asyncio.gather() -- Parallel Tasks")
print("=" * 55)

async def make_full_meal():
    """Make a burger, fries, and drink AT THE SAME TIME."""
    print("--- Async (all at once) ---")
    start = time.time()

    # gather() runs all three concurrently!
    results = await asyncio.gather(
        async_cook_burger(),   # Takes 3 seconds
        async_cook_fries(),    # Takes 2 seconds
        async_pour_drink(),    # Takes 1 second
    )

    elapsed = time.time() - start
    print(f"\nOrder ready: {', '.join(results)}")
    print(f"Total time: {elapsed:.1f} seconds (all ran concurrently!)")
    print()
    print("Sync took ~6 seconds. Async took ~3 seconds.")
    print("We saved time because tasks ran in PARALLEL!")

asyncio.run(make_full_meal())
print()

# Line-by-line:
# asyncio.gather(coro1, coro2, coro3)
#   -- Runs ALL coroutines concurrently (at the same time).
#   -- Returns a list of results in the SAME ORDER as the arguments.
#   -- Total time = time of the SLOWEST task (3 sec), not sum (6 sec).


# ---- Step 6: Real-World Pattern -- Fetching Multiple URLs ----
print("=" * 55)
print("6. Real-World Pattern: Simulated URL Fetching")
print("=" * 55)

# In real code, you'd use aiohttp for async HTTP requests.
# Here we'll simulate it with asyncio.sleep.

async def fetch_url(url, delay):
    """Simulate fetching a URL that takes `delay` seconds."""
    print(f"  Fetching {url}...")
    await asyncio.sleep(delay)    # Simulates network delay
    return {"url": url, "status": 200, "data": f"Data from {url}"}

async def fetch_all_urls():
    """Fetch multiple URLs concurrently."""
    urls = [
        ("https://api.example.com/users", 2),
        ("https://api.example.com/posts", 3),
        ("https://api.example.com/comments", 1),
        ("https://api.example.com/albums", 2),
    ]

    start = time.time()

    # Create tasks for all URLs:
    tasks = [fetch_url(url, delay) for url, delay in urls]

    # Run them all concurrently:
    results = await asyncio.gather(*tasks)

    elapsed = time.time() - start

    print(f"\n  All {len(results)} URLs fetched in {elapsed:.1f} seconds!")
    print(f"  (Sequential would have taken {sum(d for _, d in urls)} seconds)")
    print()
    for result in results:
        print(f"  [{result['status']}] {result['url']}")

asyncio.run(fetch_all_urls())
print()


# ---- Step 7: Error Handling in Async Code ----
print("=" * 55)
print("7. Error Handling in Async Code")
print("=" * 55)

async def might_fail(name, should_fail=False):
    """A task that might raise an error."""
    await asyncio.sleep(1)
    if should_fail:
        raise ValueError(f"{name} failed!")
    return f"{name} succeeded"

async def demo_error_handling():
    """Show how to handle errors in async code."""

    # Method 1: try/except around individual awaits
    print("--- Method 1: try/except on individual tasks ---")
    try:
        result = await might_fail("Task A", should_fail=True)
    except ValueError as e:
        print(f"  Caught: {e}")

    # Method 2: return_exceptions in gather
    print("\n--- Method 2: return_exceptions=True ---")
    results = await asyncio.gather(
        might_fail("Task 1", should_fail=False),
        might_fail("Task 2", should_fail=True),    # This one will fail
        might_fail("Task 3", should_fail=False),
        return_exceptions=True    # Don't crash, return errors as results
    )

    for i, result in enumerate(results, 1):
        if isinstance(result, Exception):
            print(f"  Task {i}: ERROR - {result}")
        else:
            print(f"  Task {i}: {result}")

asyncio.run(demo_error_handling())
print()


# ---- Step 8: asyncio.create_task() -- Fire and Manage Tasks ----
print("=" * 55)
print("8. asyncio.create_task() -- More Control")
print("=" * 55)

async def background_work(name, duration):
    """Simulates background work."""
    print(f"  [{name}] Started (will take {duration}s)")
    await asyncio.sleep(duration)
    print(f"  [{name}] Finished!")
    return f"{name} result"

async def demo_create_task():
    """Demonstrate creating and managing individual tasks."""

    # Create tasks (they start running immediately!):
    task1 = asyncio.create_task(background_work("Download", 3))
    task2 = asyncio.create_task(background_work("Process", 2))
    task3 = asyncio.create_task(background_work("Upload", 1))

    print("  All tasks launched! Doing other work...")
    await asyncio.sleep(0.5)  # Simulate doing other work
    print("  ...other work done. Now waiting for tasks.\n")

    # Wait for specific tasks:
    result1 = await task1
    result2 = await task2
    result3 = await task3

    print(f"\n  Results: {result1}, {result2}, {result3}")

asyncio.run(demo_create_task())
print()


# ---- Step 9: When to Use Async ----
print("=" * 55)
print("9. When to Use Async (and When NOT To)")
print("=" * 55)
print("""
USE ASYNC when your code spends time WAITING:
  - Making HTTP requests (fetching APIs)
  - Reading/writing files
  - Querying databases
  - Waiting for user input in web servers
  - WebSocket connections
  - Any I/O-bound operation

DON'T USE ASYNC for:
  - Math calculations (use multiprocessing instead)
  - Simple scripts that only do one thing
  - Code that doesn't wait for anything

RULE OF THUMB:
  If your code says "wait for this response," async helps.
  If your code says "calculate this number," async doesn't help.

COMMON ASYNC LIBRARIES:
  aiohttp      -- async HTTP requests (like requests but async)
  aiofiles     -- async file operations
  asyncpg      -- async PostgreSQL
  motor        -- async MongoDB
  FastAPI      -- async web framework
  websockets   -- async WebSocket client/server
""")


# ---- Step 10: Practical Example -- Async Timer ----
print("=" * 55)
print("10. Practical Example: Async Countdown Timers")
print("=" * 55)

async def countdown(name, seconds):
    """Count down from `seconds` to 0."""
    for i in range(seconds, 0, -1):
        print(f"  {name}: {i}...")
        await asyncio.sleep(1)
    print(f"  {name}: DONE!")
    return f"{name} completed"

async def run_countdowns():
    """Run multiple countdowns at the same time."""
    start = time.time()

    results = await asyncio.gather(
        countdown("Timer A", 3),
        countdown("Timer B", 5),
        countdown("Timer C", 2),
    )

    elapsed = time.time() - start
    print(f"\nAll timers finished in {elapsed:.1f}s")
    print(f"Results: {results}")

asyncio.run(run_countdowns())
print()


# --- WHAT JUST HAPPENED? ---
# 1. Synchronous code waits for each task to finish before starting
#    the next one. Total time = sum of all tasks.
# 2. Asynchronous code starts multiple tasks and works on them
#    concurrently. Total time = time of the slowest task.
# 3. `async def` declares a coroutine (async function).
# 4. `await` pauses the current function and lets others run.
# 5. `asyncio.run()` starts the async event loop.
# 6. `asyncio.gather()` runs multiple coroutines concurrently.
# 7. `asyncio.create_task()` launches a task in the background.
# 8. Use asyncio.sleep() (not time.sleep()) in async code.
#
# Food court analogy recap:
#   Sync  = Order at one counter, wait, go to next counter, wait...
#   Async = Order at all counters, then collect food as it's ready.
#   async def = "I'm a counter that might need cooking time"
#   await     = "Go do something else while I cook this"
#   gather()  = "Order from all counters at once"


# --- KEY TAKEAWAYS ---
# 1. async def creates a coroutine function
# 2. await pauses the coroutine and lets others run
# 3. asyncio.run() is the entry point for async code
# 4. asyncio.gather() runs multiple tasks concurrently
# 5. asyncio.create_task() starts a task in the background
# 6. Use asyncio.sleep() instead of time.sleep() in async code
# 7. Async is for I/O-bound tasks (network, files, databases)
# 8. Async is NOT for CPU-bound tasks (math, processing)
# 9. Always handle errors in async code (return_exceptions=True)


# --- TRY IT YOURSELF ---
# 1. Create 3 async functions that simulate different API calls
#    (with different delays) and run them concurrently with gather().
# 2. Modify the countdown example to have 5 timers with different durations.
# 3. Create an async function that "downloads" 10 files (simulated with
#    asyncio.sleep) and tracks progress.
# 4. Add error handling: make one of your tasks randomly fail and handle
#    the error gracefully.
# 5. Challenge: Convert the requests example from Lesson 3 to use
#    async code with aiohttp (you'll need to pip install aiohttp).
