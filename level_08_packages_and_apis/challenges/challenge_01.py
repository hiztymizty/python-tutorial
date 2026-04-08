# ============================================
# Level 8 - Challenge 1: Virtual Environment Setup
# ============================================
# Difficulty: Beginner
#
# YOUR MISSION:
# Follow the steps below in your TERMINAL to create a virtual
# environment, activate it, and install a package.
#
# This challenge is about terminal commands, not Python code.
# The code below will VERIFY that you completed each step.
# ============================================

import sys
import subprocess


def check_step_1():
    """Step 1: Are we inside a virtual environment?"""
    in_venv = sys.prefix != sys.base_prefix
    if in_venv:
        print("[PASS] Step 1: You ARE inside a virtual environment!")
        print(f"       Location: {sys.prefix}")
    else:
        print("[FAIL] Step 1: You are NOT inside a virtual environment.")
        print()
        print("  To fix this, run these commands in your terminal:")
        print()
        print("  1. Create a venv:")
        print("       python -m venv my_env")
        print()
        print("  2. Activate it:")
        print("       Windows:   my_env\\Scripts\\activate")
        print("       Mac/Linux: source my_env/bin/activate")
        print()
        print("  3. Run this script again:")
        print("       python challenge_01.py")
    return in_venv


def check_step_2():
    """Step 2: Is the 'requests' library installed?"""
    try:
        import requests
        print(f"[PASS] Step 2: 'requests' is installed! (version {requests.__version__})")
        return True
    except ImportError:
        print("[FAIL] Step 2: 'requests' is not installed.")
        print()
        print("  To fix this, run:")
        print("       pip install requests")
        print()
        print("  Then run this script again.")
        return False


def check_step_3():
    """Step 3: Can you make a test request?"""
    try:
        import requests
        response = requests.get(
            "https://jsonplaceholder.typicode.com/posts/1",
            timeout=10
        )
        if response.status_code == 200:
            print("[PASS] Step 3: Successfully made an API request!")
            print(f"       Title: {response.json()['title'][:50]}...")
            return True
        else:
            print(f"[FAIL] Step 3: Got status {response.status_code}")
            return False
    except Exception as e:
        print(f"[FAIL] Step 3: {e}")
        return False


if __name__ == "__main__":
    print("=" * 55)
    print("Challenge 1: Virtual Environment Verification")
    print("=" * 55)
    print()

    results = []
    results.append(check_step_1())
    print()
    results.append(check_step_2())
    print()
    results.append(check_step_3())
    print()

    passed = sum(results)
    total = len(results)
    print("=" * 55)
    print(f"Result: {passed}/{total} steps completed")
    if passed == total:
        print("Excellent! You've mastered virtual environments!")
    else:
        print("Keep going! Follow the instructions above to fix failures.")
    print("=" * 55)
