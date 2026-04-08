# ============================================
# Level 8 - Challenge 5: Build a Simple API Client
# ============================================
# Difficulty: Intermediate
#
# YOUR MISSION:
# Build a complete API client that can:
# 1. Fetch data from JSONPlaceholder API
# 2. Display results in a formatted way
# 3. Save results to a JSON file
# 4. Load and display saved results
#
# API Base URL: https://jsonplaceholder.typicode.com
#
# Endpoints to use:
#   /users          -- List of users
#   /users/{id}     -- Single user
#   /posts          -- List of posts
#   /posts/{id}     -- Single post
#   /todos          -- List of todos
#   /todos?userId=X -- Todos for a specific user
#
# Requirements:
# - Use a class to organize your client
# - Handle all errors gracefully
# - Use timeouts on all requests
# - Save results to JSON files
# - Pretty-print all output
# ============================================

import requests
import json
import os


class JSONPlaceholderClient:
    """
    A client for the JSONPlaceholder API.

    TODO: Implement all methods below.
    """

    def __init__(self):
        self.base_url = "https://jsonplaceholder.typicode.com"
        self.timeout = 10
        self.save_dir = "api_results"

    def _request(self, endpoint, params=None):
        """
        TODO: Internal method to make GET requests.

        - Build the full URL from base_url + endpoint
        - Make the request with timeout
        - Handle errors (HTTPError, ConnectionError, Timeout)
        - Return the parsed JSON, or None on failure
        """
        # YOUR CODE HERE
        pass

    def get_users(self):
        """
        TODO: Fetch all users.
        Return a list of user dictionaries.
        """
        # YOUR CODE HERE
        pass

    def get_user(self, user_id):
        """
        TODO: Fetch a single user by ID.
        Return a user dictionary or None.
        """
        # YOUR CODE HERE
        pass

    def get_user_posts(self, user_id):
        """
        TODO: Fetch all posts by a specific user.
        Hint: Use params={"userId": user_id}
        Return a list of post dictionaries.
        """
        # YOUR CODE HERE
        pass

    def get_user_todos(self, user_id):
        """
        TODO: Fetch all todos for a specific user.
        Return a list of todo dictionaries.
        """
        # YOUR CODE HERE
        pass

    def display_user_summary(self, user_id):
        """
        TODO: Display a complete summary of a user:
        - Name, email, company, city
        - Number of posts they've written
        - Number of todos (completed vs total)

        Example output:
            === User Summary ===
            Name:    Leanne Graham
            Email:   Sincere@april.biz
            Company: Romaguera-Crona
            City:    Gwenborough
            Posts:   10
            Todos:   20 (11 completed, 9 remaining)
        """
        # YOUR CODE HERE
        pass

    def save_results(self, data, filename):
        """
        TODO: Save data to a JSON file in the save_dir folder.

        - Create the save_dir if it doesn't exist
        - Save with indent=4
        - Print confirmation with file path
        """
        # YOUR CODE HERE
        pass

    def load_results(self, filename):
        """
        TODO: Load data from a JSON file in the save_dir folder.

        - Return the parsed data, or None if file doesn't exist
        - Print what was loaded
        """
        # YOUR CODE HERE
        pass


def main():
    """Run the API client demo."""
    client = JSONPlaceholderClient()

    print("=" * 55)
    print("JSONPlaceholder API Client")
    print("=" * 55)

    # Task 1: Fetch and display all users
    print("\n--- Task 1: All Users ---")
    users = client.get_users()
    if users:
        for user in users:
            print(f"  [{user['id']}] {user['name']} ({user['email']})")
    print()

    # Task 2: Display detailed summary for user 1
    print("--- Task 2: User Summary ---")
    client.display_user_summary(1)
    print()

    # Task 3: Save user data to file
    print("--- Task 3: Save Results ---")
    if users:
        client.save_results(users, "all_users.json")
    print()

    # Task 4: Load saved data
    print("--- Task 4: Load Results ---")
    loaded = client.load_results("all_users.json")
    if loaded:
        print(f"  Loaded {len(loaded)} users from file")
    print()

    # Task 5: Clean up
    print("--- Cleanup ---")
    save_dir = client.save_dir
    if os.path.exists(save_dir):
        for f in os.listdir(save_dir):
            os.remove(os.path.join(save_dir, f))
        os.rmdir(save_dir)
        print(f"  Cleaned up {save_dir}/")


if __name__ == "__main__":
    main()


# ============================================
# EXPECTED OUTPUT (approximate):
# ============================================
# --- Task 1: All Users ---
#   [1] Leanne Graham (Sincere@april.biz)
#   [2] Ervin Howell (Shanna@melissa.tv)
#   ... (10 users total)
#
# --- Task 2: User Summary ---
#   === User Summary ===
#   Name:    Leanne Graham
#   Email:   Sincere@april.biz
#   Company: Romaguera-Crona
#   City:    Gwenborough
#   Posts:   10
#   Todos:   20 (11 completed, 9 remaining)
#
# --- Task 3: Save Results ---
#   Saved to api_results/all_users.json
#
# --- Task 4: Load Results ---
#   Loaded 10 users from file
# ============================================
