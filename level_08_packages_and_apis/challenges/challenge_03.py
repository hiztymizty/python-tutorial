# ============================================
# Level 8 - Challenge 3: Fetch a Joke from an API
# ============================================
# Difficulty: Beginner-Intermediate
#
# YOUR MISSION:
# Use the `requests` library to fetch a random joke from
# the Official Joke API and display it nicely.
#
# API: https://official-joke-api.appspot.com/random_joke
#
# The API returns JSON like:
# {
#     "id": 1,
#     "type": "general",
#     "setup": "Why did the chicken cross the road?",
#     "punchline": "To get to the other side!"
# }
#
# Requirements:
# 1. Fetch a random joke from the API
# 2. Display the setup and punchline nicely
# 3. Handle errors (no internet, API down, etc.)
# 4. BONUS: Fetch 10 jokes and let the user pick a category
#
# Hint: For 10 jokes, use:
#   https://official-joke-api.appspot.com/random_ten
# ============================================

import requests


def fetch_random_joke():
    """
    TODO: Fetch a single random joke from the API.

    Returns a dictionary with 'setup' and 'punchline' keys,
    or None if the request fails.

    Steps:
    1. Use requests.get() to fetch from the API URL
    2. Check the status code
    3. Parse the JSON response
    4. Return the parsed data
    5. Handle exceptions with try/except
    """
    # YOUR CODE HERE
    pass


def display_joke(joke):
    """
    TODO: Display a joke nicely.

    Takes a dictionary with 'setup' and 'punchline' keys.
    Print the setup, then a pause, then the punchline.
    """
    # YOUR CODE HERE
    pass


def fetch_multiple_jokes(count=10):
    """
    BONUS TODO: Fetch multiple jokes.

    Use: https://official-joke-api.appspot.com/random_ten

    Returns a list of joke dictionaries, or an empty list on failure.
    """
    # YOUR CODE HERE
    pass


# --- Main Program ---
if __name__ == "__main__":
    print("=" * 55)
    print("Random Joke Generator")
    print("=" * 55)
    print()

    # Test 1: Fetch and display a single joke
    print("--- Fetching a random joke ---")
    joke = fetch_random_joke()
    if joke:
        display_joke(joke)
    else:
        print("Could not fetch a joke. Check your internet connection.")
    print()

    # Test 2: Fetch multiple jokes (BONUS)
    print("--- BONUS: Fetching 10 jokes ---")
    jokes = fetch_multiple_jokes()
    if jokes:
        for i, joke in enumerate(jokes, 1):
            print(f"\nJoke #{i}:")
            display_joke(joke)
    else:
        print("Could not fetch jokes.")


# ============================================
# EXPECTED OUTPUT (example -- jokes will vary):
# ============================================
# --- Fetching a random joke ---
# Q: Why did the chicken cross the road?
# A: To get to the other side!
#
# --- BONUS: Fetching 10 jokes ---
# Joke #1:
# Q: What do you call a fake noodle?
# A: An impasta!
# ...
# ============================================
