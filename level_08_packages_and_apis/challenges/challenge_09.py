# ============================================
# Level 8 - Challenge 9: Convert Sync to Async
# ============================================
# Difficulty: Advanced
#
# YOUR MISSION:
# Below is a SYNCHRONOUS script that fetches data from multiple
# API endpoints one at a time. Your job is to convert it to use
# ASYNC code so all requests happen concurrently.
#
# Requirements:
# 1. Convert the synchronous functions to async versions
# 2. Use asyncio.gather() to run them concurrently
# 3. Compare the execution times (sync vs async)
# 4. Handle errors in the async version
#
# NOTE: Since we're simulating API calls with asyncio.sleep,
# you don't need aiohttp for this challenge. In a real project,
# you would use aiohttp for actual async HTTP requests.
# ============================================

import asyncio
import time


# ============================================
# THE SYNCHRONOUS VERSION (already complete)
# ============================================

def sync_fetch_users():
    """Simulates fetching user data (takes 2 seconds)."""
    print("  [SYNC] Fetching users...")
    time.sleep(2)
    users = [
        {"id": 1, "name": "Alice"},
        {"id": 2, "name": "Bob"},
        {"id": 3, "name": "Charlie"},
    ]
    print("  [SYNC] Users fetched!")
    return users


def sync_fetch_posts():
    """Simulates fetching post data (takes 3 seconds)."""
    print("  [SYNC] Fetching posts...")
    time.sleep(3)
    posts = [
        {"id": 1, "title": "Hello World", "userId": 1},
        {"id": 2, "title": "Python is Great", "userId": 2},
    ]
    print("  [SYNC] Posts fetched!")
    return posts


def sync_fetch_comments():
    """Simulates fetching comment data (takes 1.5 seconds)."""
    print("  [SYNC] Fetching comments...")
    time.sleep(1.5)
    comments = [
        {"id": 1, "body": "Nice post!", "postId": 1},
        {"id": 2, "body": "Thanks!", "postId": 1},
        {"id": 3, "body": "Great article", "postId": 2},
    ]
    print("  [SYNC] Comments fetched!")
    return comments


def sync_fetch_todos():
    """Simulates fetching todo data (takes 1 second)."""
    print("  [SYNC] Fetching todos...")
    time.sleep(1)
    todos = [
        {"id": 1, "title": "Learn Python", "completed": True},
        {"id": 2, "title": "Learn Async", "completed": False},
    ]
    print("  [SYNC] Todos fetched!")
    return todos


def sync_main():
    """Run all fetches synchronously."""
    start = time.time()

    users = sync_fetch_users()        # 2 seconds
    posts = sync_fetch_posts()        # 3 seconds
    comments = sync_fetch_comments()  # 1.5 seconds
    todos = sync_fetch_todos()        # 1 second

    elapsed = time.time() - start

    print(f"\n  Results:")
    print(f"    Users:    {len(users)}")
    print(f"    Posts:    {len(posts)}")
    print(f"    Comments: {len(comments)}")
    print(f"    Todos:    {len(todos)}")
    print(f"  Total time: {elapsed:.1f} seconds")
    return elapsed


# ============================================
# YOUR ASYNC VERSION (TODO: implement this!)
# ============================================

async def async_fetch_users():
    """
    TODO: Convert sync_fetch_users to async.
    Replace time.sleep with asyncio.sleep.
    """
    # YOUR CODE HERE
    pass


async def async_fetch_posts():
    """
    TODO: Convert sync_fetch_posts to async.
    """
    # YOUR CODE HERE
    pass


async def async_fetch_comments():
    """
    TODO: Convert sync_fetch_comments to async.
    """
    # YOUR CODE HERE
    pass


async def async_fetch_todos():
    """
    TODO: Convert sync_fetch_todos to async.
    """
    # YOUR CODE HERE
    pass


async def async_main():
    """
    TODO: Run all fetches CONCURRENTLY with asyncio.gather().

    Steps:
    1. Record the start time
    2. Use asyncio.gather() to run all 4 fetch functions at once
    3. Unpack the results
    4. Print the results and elapsed time
    5. Return the elapsed time
    """
    # YOUR CODE HERE
    pass


# ============================================
# BONUS: Error-resistant async version
# ============================================

async def async_fetch_with_error():
    """Simulates a fetch that FAILS after 2 seconds."""
    print("  [ASYNC] Fetching (will fail)...")
    await asyncio.sleep(2)
    raise ConnectionError("Server is down!")


async def bonus_error_handling():
    """
    BONUS TODO: Run fetches where one of them fails.

    Use asyncio.gather() with return_exceptions=True.
    Check each result -- if it's an Exception, handle it.
    The other successful results should still be available.
    """
    # YOUR CODE HERE
    pass


# --- Main Program ---
if __name__ == "__main__":
    print("=" * 55)
    print("Challenge 9: Sync to Async Conversion")
    print("=" * 55)

    # Run synchronous version
    print("\n--- Synchronous Version ---")
    sync_time = sync_main()

    # Run async version
    print("\n--- Asynchronous Version ---")
    async_time = asyncio.run(async_main()) if async_main else 0

    # Compare
    if sync_time and async_time:
        print("\n--- Comparison ---")
        print(f"  Sync time:  {sync_time:.1f} seconds")
        print(f"  Async time: {async_time:.1f} seconds")
        speedup = sync_time / async_time if async_time > 0 else 0
        print(f"  Speedup:    {speedup:.1f}x faster!")
        saved = sync_time - async_time
        print(f"  Time saved: {saved:.1f} seconds")

    # BONUS: Error handling
    print("\n--- BONUS: Error Handling ---")
    asyncio.run(bonus_error_handling())

    print("\nChallenge complete!")


# ============================================
# EXPECTED OUTPUT (approximate):
# ============================================
# --- Synchronous Version ---
#   [SYNC] Fetching users...
#   [SYNC] Users fetched!
#   [SYNC] Fetching posts...
#   [SYNC] Posts fetched!
#   [SYNC] Fetching comments...
#   [SYNC] Comments fetched!
#   [SYNC] Fetching todos...
#   [SYNC] Todos fetched!
#   Total time: 7.5 seconds
#
# --- Asynchronous Version ---
#   [ASYNC] Fetching users...
#   [ASYNC] Fetching posts...
#   [ASYNC] Fetching comments...
#   [ASYNC] Fetching todos...
#   [ASYNC] Users fetched!
#   [ASYNC] Comments fetched!
#   [ASYNC] Todos fetched!
#   [ASYNC] Posts fetched!
#   Total time: 3.0 seconds
#
# --- Comparison ---
#   Sync time:  7.5 seconds
#   Async time: 3.0 seconds
#   Speedup:    2.5x faster!
#   Time saved: 4.5 seconds
# ============================================
