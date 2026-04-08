# ============================================
# Level 8 - Challenge 6: File Organizer
# ============================================
# Difficulty: Intermediate
#
# YOUR MISSION:
# Build a file organizer that sorts files into folders based
# on their file extension. This is a real-world utility you
# can actually use to clean up your Downloads folder!
#
# Given a messy folder with mixed files:
#   report.pdf, photo.jpg, script.py, data.csv, notes.txt,
#   song.mp3, movie.mp4, style.css, app.js, image.png
#
# Organize them into subfolders:
#   Documents/  --> .pdf, .txt, .doc, .docx
#   Images/     --> .jpg, .png, .gif, .svg
#   Code/       --> .py, .js, .css, .html
#   Data/       --> .csv, .json, .xml
#   Media/      --> .mp3, .mp4, .wav, .avi
#   Other/      --> anything else
#
# Requirements:
# 1. Create a demo folder with sample files
# 2. Scan the folder and categorize files by extension
# 3. Create category subfolders
# 4. Move files into the correct subfolders
# 5. Print a summary of what was organized
# 6. BONUS: Add an "undo" feature that moves files back
#
# Use pathlib for all path operations!
# ============================================

from pathlib import Path
import shutil


# File category mapping:
CATEGORIES = {
    "Documents": [".pdf", ".txt", ".doc", ".docx", ".odt", ".rtf"],
    "Images":    [".jpg", ".jpeg", ".png", ".gif", ".svg", ".bmp", ".webp"],
    "Code":      [".py", ".js", ".css", ".html", ".java", ".cpp", ".rb"],
    "Data":      [".csv", ".json", ".xml", ".yaml", ".yml", ".sql"],
    "Media":     [".mp3", ".mp4", ".wav", ".avi", ".mov", ".flac"],
}


def create_demo_folder(folder_path):
    """
    TODO: Create a demo folder with sample files for testing.

    Create these files (they can be empty or have simple content):
    - report.pdf, notes.txt, readme.doc
    - photo.jpg, logo.png, banner.gif
    - script.py, style.css, app.js
    - data.csv, config.json
    - song.mp3, clip.mp4
    - mystery.xyz (an "Other" file)

    Hint: Use Path.mkdir() and Path.write_text()
    """
    # YOUR CODE HERE
    pass


def get_category(extension):
    """
    TODO: Determine which category a file extension belongs to.

    Loop through CATEGORIES and check if the extension is in any list.
    Return the category name, or "Other" if not found.

    Example:
        get_category(".pdf") --> "Documents"
        get_category(".xyz") --> "Other"
    """
    # YOUR CODE HERE
    pass


def scan_folder(folder_path):
    """
    TODO: Scan a folder and return a dict mapping categories to file lists.

    Example return:
    {
        "Documents": [Path("report.pdf"), Path("notes.txt")],
        "Images": [Path("photo.jpg"), Path("logo.png")],
        ...
    }

    Only include FILES (not directories).
    Use pathlib's .iterdir() or .glob("*").
    """
    # YOUR CODE HERE
    pass


def organize_files(folder_path, plan):
    """
    TODO: Move files into category subfolders.

    For each category in the plan:
    1. Create the subfolder if it doesn't exist
    2. Move each file into the subfolder
    3. Track what was moved for the summary

    Use shutil.move() or Path.rename() to move files.
    Return a list of (filename, category) tuples for the summary.
    """
    # YOUR CODE HERE
    pass


def print_summary(moves):
    """
    TODO: Print a nice summary of what was organized.

    Example:
        === Organization Summary ===
        Documents (3 files):
          - report.pdf
          - notes.txt
          - readme.doc
        Images (3 files):
          - photo.jpg
          ...
        Total: 14 files organized into 6 categories
    """
    # YOUR CODE HERE
    pass


def cleanup_demo(folder_path):
    """Remove the demo folder and all its contents."""
    folder = Path(folder_path)
    if folder.exists():
        shutil.rmtree(folder)
        print(f"Cleaned up: {folder}")


# --- Main Program ---
if __name__ == "__main__":
    print("=" * 55)
    print("Challenge 6: File Organizer")
    print("=" * 55)
    print()

    demo_folder = Path.cwd() / "messy_folder_demo"

    # Step 1: Create demo folder
    print("--- Step 1: Creating demo folder ---")
    create_demo_folder(demo_folder)
    print()

    # Step 2: Scan and categorize
    print("--- Step 2: Scanning folder ---")
    plan = scan_folder(demo_folder)
    if plan:
        for category, files in plan.items():
            print(f"  {category}: {[f.name for f in files]}")
    print()

    # Step 3: Organize!
    print("--- Step 3: Organizing files ---")
    moves = organize_files(demo_folder, plan)
    print()

    # Step 4: Summary
    print("--- Step 4: Summary ---")
    print_summary(moves)
    print()

    # Step 5: Verify with tree view
    print("--- Step 5: Verify (tree view) ---")
    if demo_folder.exists():
        for item in sorted(demo_folder.rglob("*")):
            depth = len(item.relative_to(demo_folder).parts) - 1
            indent = "  " * depth
            if item.is_dir():
                print(f"  {indent}{item.name}/")
            else:
                print(f"  {indent}{item.name}")
    print()

    # Cleanup
    print("--- Cleanup ---")
    cleanup_demo(demo_folder)


# ============================================
# EXPECTED OUTPUT (approximate):
# ============================================
# --- Step 2: Scanning folder ---
#   Documents: ['report.pdf', 'notes.txt', 'readme.doc']
#   Images: ['photo.jpg', 'logo.png', 'banner.gif']
#   Code: ['script.py', 'style.css', 'app.js']
#   Data: ['data.csv', 'config.json']
#   Media: ['song.mp3', 'clip.mp4']
#   Other: ['mystery.xyz']
#
# --- Step 5: Verify (tree view) ---
#   Code/
#     app.js
#     script.py
#     style.css
#   Data/
#     config.json
#     data.csv
#   Documents/
#     notes.txt
#     readme.doc
#     report.pdf
#   ...
# ============================================
