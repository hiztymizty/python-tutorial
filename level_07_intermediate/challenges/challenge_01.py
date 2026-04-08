# ============================================
# Level 7 - Challenge 1: Read a Text File and Count Words/Lines
# ============================================
# MISSION: Read a text file and report statistics about it.
#
# Instructions:
# 1. Create a sample text file (or use the one created below)
# 2. Read the file and count:
#    - Total number of lines
#    - Total number of words
#    - Total number of characters
#    - The longest line
#    - The most common word
# 3. Print a formatted report
# ============================================

# --- STARTER CODE ---
# We'll create a sample file first, then analyze it.

sample_text = """Python is an amazing programming language.
It was created by Guido van Rossum in 1991.
Python is known for its simple and readable syntax.
Many developers love Python because it is versatile.
You can use Python for web development, data science, and automation.
Python has a large and active community.
Learning Python is a great investment in your career.
Python is free and open source.
The Python community is welcoming to beginners.
Python makes programming fun and productive."""

# Step 1: Create the sample file
sample_file = "challenge_01_sample.txt"
with open(sample_file, "w") as f:
    f.write(sample_text.strip())

print(f"Sample file '{sample_file}' created!\n")


# ============================================
# YOUR CODE HERE - Analyze the file
# ============================================

# Hint 1: Open the file with open() and read all lines with .readlines()
# Hint 2: Use .split() to count words in each line
# Hint 3: Use a dictionary to count word frequency
# Hint 4: The max() function with a key= argument can find the longest line

# --- SOLUTION (try yourself first!) ---
# Scroll down to see the solution...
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
#

def analyze_file(filename):
    """Read a file and print statistics."""
    with open(filename, "r") as f:
        lines = f.readlines()

    # Basic counts
    total_lines = len(lines)
    total_words = sum(len(line.split()) for line in lines)
    total_chars = sum(len(line) for line in lines)

    # Longest line
    longest_line = max(lines, key=len).strip()

    # Most common word
    word_counts = {}
    for line in lines:
        for word in line.strip().lower().split():
            # Remove punctuation
            clean_word = word.strip(".,!?;:'\"")
            if clean_word:
                word_counts[clean_word] = word_counts.get(clean_word, 0) + 1

    most_common = max(word_counts, key=word_counts.get)

    # Print report
    print("=" * 50)
    print(f"FILE ANALYSIS: {filename}")
    print("=" * 50)
    print(f"Total lines:      {total_lines}")
    print(f"Total words:      {total_words}")
    print(f"Total characters: {total_chars}")
    print(f"Longest line:     \"{longest_line}\"")
    print(f"Most common word: \"{most_common}\" ({word_counts[most_common]} times)")
    print("=" * 50)

    # Word frequency top 5
    print("\nTop 5 most common words:")
    sorted_words = sorted(word_counts.items(), key=lambda x: x[1], reverse=True)
    for word, count in sorted_words[:5]:
        bar = "#" * count
        print(f"  {word:15s} {count:3d} {bar}")


analyze_file(sample_file)

# Clean up
import os
os.remove(sample_file)
print(f"\nCleaned up: {sample_file} deleted.")
