# ============================================
# Level 8 - Challenge 2: requirements.txt
# ============================================
# Difficulty: Beginner
#
# YOUR MISSION:
# 1. Create a requirements.txt file listing packages to install.
# 2. Install packages from it.
# 3. Verify the installation.
#
# Instructions:
# A. Create a file called "requirements.txt" in THIS folder
#    with the following contents (one package per line):
#
#        requests>=2.28.0
#        python-dotenv>=1.0.0
#
# B. Install from it:
#        pip install -r requirements.txt
#
# C. Run this script to verify:
#        python challenge_02.py
# ============================================

import os
import sys


def check_requirements_file():
    """Check if requirements.txt exists and has correct format."""
    req_path = os.path.join(os.path.dirname(__file__), "requirements.txt")

    if not os.path.exists(req_path):
        # Also check parent directory
        req_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "requirements.txt")

    if not os.path.exists(req_path):
        print("[FAIL] requirements.txt not found!")
        print()
        print("  Create a file called 'requirements.txt' with:")
        print("      requests>=2.28.0")
        print("      python-dotenv>=1.0.0")
        return False

    with open(req_path, "r") as f:
        content = f.read().strip()

    lines = [line.strip() for line in content.splitlines() if line.strip() and not line.strip().startswith("#")]

    if len(lines) < 2:
        print("[FAIL] requirements.txt needs at least 2 packages.")
        return False

    print(f"[PASS] requirements.txt found with {len(lines)} packages:")
    for line in lines:
        print(f"       - {line}")
    return True


def check_package_installed(package_name):
    """Check if a package is installed."""
    try:
        module = __import__(package_name.replace("-", "_"))
        version = getattr(module, "__version__", "unknown")
        print(f"[PASS] {package_name} is installed (version {version})")
        return True
    except ImportError:
        print(f"[FAIL] {package_name} is NOT installed.")
        print(f"       Run: pip install -r requirements.txt")
        return False


def bonus_freeze_check():
    """Bonus: Show what pip freeze would output."""
    print("\n--- BONUS: Your installed packages ---")
    print("In a real project, you'd run: pip freeze > requirements.txt")
    print("This captures EXACT versions for reproducibility.")
    print()

    import subprocess
    result = subprocess.run(
        [sys.executable, "-m", "pip", "list", "--format=columns"],
        capture_output=True, text=True
    )
    # Show just the first few lines
    lines = result.stdout.strip().splitlines()
    for line in lines[:10]:
        print(f"  {line}")
    if len(lines) > 10:
        print(f"  ... and {len(lines) - 10} more packages")


if __name__ == "__main__":
    print("=" * 55)
    print("Challenge 2: requirements.txt Verification")
    print("=" * 55)
    print()

    results = []
    results.append(check_requirements_file())
    print()
    results.append(check_package_installed("requests"))
    results.append(check_package_installed("dotenv"))
    print()

    passed = sum(results)
    total = len(results)
    print("=" * 55)
    print(f"Result: {passed}/{total} checks passed")
    if passed == total:
        print("Great job! You can manage dependencies like a pro!")
        bonus_freeze_check()
    else:
        print("Almost there! Follow the instructions above.")
    print("=" * 55)
