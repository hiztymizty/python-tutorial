# ============================================
# Level 7 - Challenge 2: Safely Read a File Using Context Managers
# ============================================
# MISSION: Write a function that safely reads a file and handles
#          all possible errors gracefully using context managers.
#
# Instructions:
# 1. Write a function safe_read(filename) that:
#    - Uses a context manager (with statement) to open the file
#    - Handles FileNotFoundError with a friendly message
#    - Handles PermissionError
#    - Handles any other unexpected error
#    - Returns the file content (or None if it failed)
#    - Uses try/except/else/finally
# 2. Write a function safe_write(filename, content) similarly
# 3. Test both functions with valid and invalid inputs
# ============================================

# --- STARTER CODE ---
import os

# ============================================
# YOUR CODE HERE
# ============================================

# Hint 1: Use "with open(...) as f:" for the context manager
# Hint 2: Wrap the "with" block inside try/except
# Hint 3: Use else to confirm success, finally for cleanup messages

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

def safe_read(filename):
    """Safely read a file using a context manager. Returns content or None."""
    content = None
    try:
        with open(filename, "r") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"  [ERROR] File '{filename}' does not exist.")
    except PermissionError:
        print(f"  [ERROR] No permission to read '{filename}'.")
    except IsADirectoryError:
        print(f"  [ERROR] '{filename}' is a directory, not a file.")
    except Exception as e:
        print(f"  [ERROR] Unexpected error reading '{filename}': {e}")
    else:
        print(f"  [OK] Successfully read {len(content)} characters from '{filename}'.")
    finally:
        print(f"  [INFO] Read attempt for '{filename}' complete.")

    return content


def safe_write(filename, content):
    """Safely write to a file using a context manager. Returns True/False."""
    success = False
    try:
        with open(filename, "w") as f:
            f.write(content)
    except PermissionError:
        print(f"  [ERROR] No permission to write to '{filename}'.")
    except IsADirectoryError:
        print(f"  [ERROR] '{filename}' is a directory, not a file.")
    except Exception as e:
        print(f"  [ERROR] Unexpected error writing '{filename}': {e}")
    else:
        print(f"  [OK] Successfully wrote {len(content)} characters to '{filename}'.")
        success = True
    finally:
        print(f"  [INFO] Write attempt for '{filename}' complete.")

    return success


# --- TEST IT ---
print("=" * 50)
print("Testing safe_write and safe_read")
print("=" * 50)

# Test 1: Write and read successfully
print("\n--- Test 1: Normal write/read ---")
test_file = "challenge_02_test.txt"
safe_write(test_file, "Hello, World!\nThis is a test file.\nLine 3.")
print()
content = safe_read(test_file)
if content:
    print(f"  Content: {content[:50]}...")

# Test 2: Read a nonexistent file
print("\n--- Test 2: File not found ---")
safe_read("this_file_does_not_exist.txt")

# Test 3: Read a directory (not a file)
print("\n--- Test 3: Path is a directory ---")
safe_read(".")

# Clean up
if os.path.exists(test_file):
    os.remove(test_file)
    print(f"\nCleaned up: {test_file} deleted.")
