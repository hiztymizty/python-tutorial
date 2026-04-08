# ============================================
# Level 7 - Challenge 3: Convert Between CSV and JSON Formats
# ============================================
# MISSION: Write functions to convert CSV data to JSON and back.
#
# Instructions:
# 1. Write csv_to_json(csv_filename, json_filename):
#    - Read a CSV file
#    - Convert it to a list of dictionaries
#    - Write it as a JSON file
# 2. Write json_to_csv(json_filename, csv_filename):
#    - Read a JSON file (list of dicts)
#    - Write it as a CSV file
# 3. Test with sample data
# ============================================

import csv
import json
import os

# --- Create sample CSV data ---
sample_csv = "challenge_03_data.csv"
sample_json = "challenge_03_data.json"

csv_data = """name,age,city,score
Alice,25,New York,92
Bob,30,San Francisco,85
Charlie,22,Chicago,78
Diana,28,Boston,95
Eve,35,Seattle,88"""

with open(sample_csv, "w", newline="") as f:
    f.write(csv_data)

print(f"Sample CSV file created: {sample_csv}\n")


# ============================================
# YOUR CODE HERE
# ============================================

# Hint 1: Use csv.DictReader to read CSV as list of dicts
# Hint 2: Use json.dump() with indent=2 for pretty JSON
# Hint 3: For JSON -> CSV, get keys from the first dictionary for headers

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

def csv_to_json(csv_filename, json_filename):
    """Convert a CSV file to a JSON file."""
    try:
        # Read CSV
        with open(csv_filename, "r") as csv_file:
            reader = csv.DictReader(csv_file)
            data = list(reader)

        # Write JSON
        with open(json_filename, "w") as json_file:
            json.dump(data, json_file, indent=2)

        print(f"Converted {csv_filename} -> {json_filename}")
        print(f"  {len(data)} records converted.")
        return data

    except FileNotFoundError:
        print(f"Error: {csv_filename} not found!")
        return None


def json_to_csv(json_filename, csv_filename):
    """Convert a JSON file (list of dicts) to a CSV file."""
    try:
        # Read JSON
        with open(json_filename, "r") as json_file:
            data = json.load(json_file)

        if not data:
            print("Error: JSON file is empty!")
            return False

        # Write CSV
        headers = data[0].keys()
        with open(csv_filename, "w", newline="") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=headers)
            writer.writeheader()
            writer.writerows(data)

        print(f"Converted {json_filename} -> {csv_filename}")
        print(f"  {len(data)} records converted.")
        return True

    except FileNotFoundError:
        print(f"Error: {json_filename} not found!")
        return False
    except json.JSONDecodeError:
        print(f"Error: {json_filename} is not valid JSON!")
        return False


# --- TEST IT ---
print("=" * 50)
print("Testing CSV <-> JSON conversion")
print("=" * 50)

# CSV -> JSON
print("\n--- Step 1: CSV to JSON ---")
data = csv_to_json(sample_csv, sample_json)

# Show the JSON content
print("\nJSON content:")
with open(sample_json, "r") as f:
    print(f.read())

# JSON -> CSV (round-trip)
print("--- Step 2: JSON back to CSV ---")
output_csv = "challenge_03_output.csv"
json_to_csv(sample_json, output_csv)

# Show the CSV content
print("\nCSV content:")
with open(output_csv, "r") as f:
    print(f.read())

# Verify round-trip
print("--- Step 3: Verify round-trip ---")
with open(sample_csv, "r") as f:
    original = f.read().strip()
with open(output_csv, "r") as f:
    roundtrip = f.read().strip()

if original == roundtrip:
    print("Round-trip successful! CSV -> JSON -> CSV produced identical output.")
else:
    print("Note: Output may differ slightly in formatting but data is preserved.")

# Clean up
for f in [sample_csv, sample_json, output_csv]:
    if os.path.exists(f):
        os.remove(f)
print(f"\nCleaned up temporary files.")
