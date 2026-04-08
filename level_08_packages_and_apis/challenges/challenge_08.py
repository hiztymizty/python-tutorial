# ============================================
# Level 8 - Challenge 8: Environment Variables & .env
# ============================================
# Difficulty: Intermediate
#
# YOUR MISSION:
# Practice loading configuration from environment variables
# and .env files. Build a secure configuration system.
#
# Requirements:
# 1. Create a .env file with test values
# 2. Load it with python-dotenv
# 3. Build a config validator
# 4. Use the config in a simulated API call
# 5. Clean up sensitive files
#
# IMPORTANT: This challenge creates and deletes .env files
# for demonstration purposes. In real projects, you create
# the .env file ONCE and never commit it to Git.
# ============================================

import os
from pathlib import Path


def task_1_create_env_file():
    """
    TODO: Create a .env file with the following variables:

        APP_NAME=WeatherApp
        APP_VERSION=1.0.0
        DEBUG=true
        API_KEY=demo-key-abc123
        API_BASE_URL=https://api.example.com
        MAX_RETRIES=3
        TIMEOUT=30
        LOG_LEVEL=INFO

    Write it to a file called ".env" in the current directory.
    Return the path to the file.

    Hint: Use Path.write_text() or open() with write mode.
    """
    # YOUR CODE HERE
    pass


def task_2_load_env():
    """
    TODO: Load the .env file using python-dotenv.

    Steps:
    1. Import load_dotenv from dotenv
    2. Call load_dotenv() to load the .env file
    3. Print a confirmation message
    4. Return True if successful, False if dotenv isn't installed

    Handle the case where python-dotenv is not installed
    (ImportError) -- print instructions to install it.
    """
    # YOUR CODE HERE
    pass


def task_3_build_config():
    """
    TODO: Build a configuration dictionary from environment variables.

    Read these from os.environ (with sensible defaults):
        APP_NAME     (default: "DefaultApp")
        APP_VERSION  (default: "0.0.1")
        DEBUG        (default: "false") -- convert to boolean!
        API_KEY      (default: None) -- this is REQUIRED
        API_BASE_URL (default: "https://api.example.com")
        MAX_RETRIES  (default: "3") -- convert to int!
        TIMEOUT      (default: "30") -- convert to int!
        LOG_LEVEL    (default: "WARNING")

    Return the config dict. Print each value as you load it.

    IMPORTANT: Never print the full API_KEY! Only show the first
    4 characters followed by "****" for security.
    """
    # YOUR CODE HERE
    pass


def task_4_validate_config(config):
    """
    TODO: Validate that all required config values are present and valid.

    Checks:
    1. API_KEY must not be None or empty
    2. MAX_RETRIES must be between 1 and 10
    3. TIMEOUT must be between 5 and 120
    4. LOG_LEVEL must be one of: DEBUG, INFO, WARNING, ERROR, CRITICAL

    Return a list of error messages (empty list = all valid).
    Print each check as PASS or FAIL.
    """
    # YOUR CODE HERE
    pass


def task_5_simulate_api_call(config):
    """
    TODO: Use the config to simulate an API call.

    Print something like:
        Connecting to https://api.example.com...
        Using API key: demo****
        Debug mode: ON
        Timeout: 30s
        Max retries: 3
        [Simulated] GET https://api.example.com/weather?city=London
        [Simulated] Response: 200 OK

    This is just a simulation -- don't make real HTTP requests.
    """
    # YOUR CODE HERE
    pass


def task_6_create_env_example():
    """
    TODO: Create a .env.example file (safe to commit to Git).

    It should have the same structure as .env but with placeholder values:

        # Application settings
        APP_NAME=YourAppName
        APP_VERSION=0.0.1
        DEBUG=false

        # API Configuration
        API_KEY=your-api-key-here
        API_BASE_URL=https://api.example.com

        # Performance
        MAX_RETRIES=3
        TIMEOUT=30
        LOG_LEVEL=INFO

    Return the path to the file.
    """
    # YOUR CODE HERE
    pass


def cleanup():
    """Remove the .env and .env.example files."""
    for filename in [".env", ".env.example"]:
        path = Path.cwd() / filename
        if path.exists():
            path.unlink()
            print(f"  Deleted: {filename}")


# --- Main Program ---
if __name__ == "__main__":
    print("=" * 55)
    print("Challenge 8: Environment Variables & .env")
    print("=" * 55)

    print("\n--- Task 1: Create .env file ---")
    env_path = task_1_create_env_file()
    if env_path:
        print(f"  Created: {env_path}")

    print("\n--- Task 2: Load .env file ---")
    loaded = task_2_load_env()

    print("\n--- Task 3: Build config ---")
    config = task_3_build_config()

    if config:
        print("\n--- Task 4: Validate config ---")
        errors = task_4_validate_config(config)
        if errors:
            print(f"\n  {len(errors)} validation error(s) found!")
        else:
            print("\n  All validations passed!")

        print("\n--- Task 5: Simulate API call ---")
        task_5_simulate_api_call(config)

    print("\n--- Task 6: Create .env.example ---")
    example_path = task_6_create_env_example()
    if example_path:
        print(f"  Created: {example_path}")
        # Show contents:
        content = Path(example_path).read_text()
        print(f"\n  Contents of .env.example:")
        for line in content.splitlines():
            print(f"    {line}")

    print("\n--- Cleanup ---")
    cleanup()

    print("\nChallenge complete!")


# ============================================
# EXPECTED OUTPUT (approximate):
# ============================================
# --- Task 1: Create .env file ---
#   Created: /path/to/.env
#
# --- Task 2: Load .env file ---
#   Loaded .env successfully!
#
# --- Task 3: Build config ---
#   APP_NAME:     WeatherApp
#   APP_VERSION:  1.0.0
#   DEBUG:        True
#   API_KEY:      demo****
#   API_BASE_URL: https://api.example.com
#   MAX_RETRIES:  3
#   TIMEOUT:      30
#   LOG_LEVEL:    INFO
#
# --- Task 4: Validate config ---
#   [PASS] API_KEY is set
#   [PASS] MAX_RETRIES (3) is between 1 and 10
#   [PASS] TIMEOUT (30) is between 5 and 120
#   [PASS] LOG_LEVEL (INFO) is valid
#   All validations passed!
#
# --- Task 5: Simulate API call ---
#   Connecting to https://api.example.com...
#   Using API key: demo****
#   ...
# ============================================
