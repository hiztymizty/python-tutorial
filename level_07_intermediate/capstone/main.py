# ============================================
# Level 7 Capstone: Log File Analyzer
# ============================================
# This project ties together EVERYTHING from Level 7:
# - File reading (Lesson 1)
# - Context managers (Lesson 2)
# - CSV/JSON output (Lesson 3)
# - Error handling (Lesson 4)
# - Custom exceptions (Lesson 5)
# - List comprehensions (Lesson 6)
# - Dict comprehensions (Lesson 7)
# - Generators (Lesson 8)
# - Decorators (Lesson 9)
# - map/filter (Lesson 10)
# - Regular expressions (Lesson 11)
# - Type hints (Lesson 12)
# ============================================

import re
import json
import os
import time
from functools import wraps, reduce
from typing import Optional, Union
from datetime import datetime


# ============================================
# CUSTOM EXCEPTIONS (Lesson 5)
# ============================================

class LogAnalyzerError(Exception):
    """Base exception for the Log Analyzer."""
    pass


class LogFileNotFoundError(LogAnalyzerError):
    """Raised when the log file doesn't exist."""
    def __init__(self, filename: str):
        self.filename = filename
        super().__init__(f"Log file not found: '{filename}'")


class LogParseError(LogAnalyzerError):
    """Raised when a log line can't be parsed."""
    def __init__(self, line_number: int, line: str):
        self.line_number = line_number
        self.line = line
        super().__init__(f"Cannot parse line {line_number}: '{line[:50]}...'")


# ============================================
# DECORATORS (Lesson 9)
# ============================================

def timer(func):
    """Measure execution time of a function."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start: float = time.perf_counter()
        result = func(*args, **kwargs)
        end: float = time.perf_counter()
        elapsed: float = end - start
        print(f"  [{func.__name__}] completed in {elapsed:.4f} seconds")
        return result
    return wrapper


def error_handler(func):
    """Catch and display errors gracefully."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except LogAnalyzerError as e:
            print(f"  [ERROR] {e}")
            return None
        except Exception as e:
            print(f"  [UNEXPECTED ERROR] {type(e).__name__}: {e}")
            return None
    return wrapper


# ============================================
# TYPE DEFINITIONS (Lesson 12)
# ============================================

# A parsed log entry as a dictionary
LogEntry = dict[str, Union[str, datetime]]


# ============================================
# LOG PARSER (Lessons 8, 11, 12)
# ============================================

# Regex pattern for log lines (Lesson 11)
LOG_PATTERN: str = r"^(\d{4}-\d{2}-\d{2})\s(\d{2}:\d{2}:\d{2})\s(INFO|WARNING|ERROR)\s(.+)$"
LOG_REGEX = re.compile(LOG_PATTERN)


def parse_log_line(line: str, line_number: int = 0) -> Optional[LogEntry]:
    """
    Parse a single log line into a structured dictionary.

    Args:
        line: The raw log line string
        line_number: Line number in the file (for error messages)

    Returns:
        A dictionary with date, time, level, message fields, or None if invalid
    """
    line = line.strip()
    if not line:
        return None

    match = LOG_REGEX.match(line)
    if not match:
        raise LogParseError(line_number, line)

    date_str, time_str, level, message = match.groups()

    return {
        "date": date_str,
        "time": time_str,
        "datetime": datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M:%S"),
        "level": level,
        "message": message,
        "raw": line,
    }


def read_log_lines(filename: str):
    """
    Generator that yields lines from a log file one at a time.
    (Lesson 8: Generators — memory efficient for large files!)
    """
    # Error handling (Lesson 4)
    if not os.path.exists(filename):
        raise LogFileNotFoundError(filename)

    # Context manager (Lesson 2)
    with open(filename, "r") as f:
        for line in f:
            yield line


def parse_log_file(filename: str) -> list[LogEntry]:
    """
    Parse all lines in a log file into structured entries.

    Uses generators for reading and error handling for bad lines.
    """
    entries: list[LogEntry] = []
    errors: list[str] = []

    for line_num, line in enumerate(read_log_lines(filename), 1):
        try:
            entry = parse_log_line(line, line_num)
            if entry:
                entries.append(entry)
        except LogParseError as e:
            errors.append(str(e))

    if errors:
        print(f"  [WARNING] {len(errors)} lines could not be parsed:")
        for error in errors[:5]:  # Show first 5 errors
            print(f"    - {error}")
        if len(errors) > 5:
            print(f"    ... and {len(errors) - 5} more")

    return entries


# ============================================
# ANALYSIS FUNCTIONS (Lessons 6, 7, 10, 12)
# ============================================

def count_by_level(entries: list[LogEntry]) -> dict[str, int]:
    """Count entries per severity level. (Dict comprehension — Lesson 7)"""
    levels: set[str] = {entry["level"] for entry in entries}  # Set comprehension!
    return {level: len([e for e in entries if e["level"] == level]) for level in sorted(levels)}


def filter_by_level(entries: list[LogEntry], level: str) -> list[LogEntry]:
    """Filter entries by severity level. (filter — Lesson 10)"""
    return list(filter(lambda e: e["level"] == level, entries))


def search_entries(entries: list[LogEntry], keyword: str) -> list[LogEntry]:
    """Search entries containing a keyword. (Regex — Lesson 11)"""
    pattern = re.compile(keyword, re.IGNORECASE)
    return [entry for entry in entries if pattern.search(entry["message"])]


def get_time_range(entries: list[LogEntry]) -> tuple[str, str]:
    """Get the earliest and latest timestamps. (Lesson 12 — type hints)"""
    if not entries:
        return ("N/A", "N/A")
    times: list[str] = [f"{e['date']} {e['time']}" for e in entries]
    return (min(times), max(times))


def get_hourly_distribution(entries: list[LogEntry]) -> dict[str, int]:
    """Count entries per hour. (Comprehension + map — Lessons 6, 10)"""
    hours: list[str] = list(map(lambda e: e["time"][:2] + ":00", entries))
    unique_hours: set[str] = set(hours)
    return {hour: hours.count(hour) for hour in sorted(unique_hours)}


def extract_ips(entries: list[LogEntry]) -> list[str]:
    """Extract unique IP addresses from log messages. (Regex — Lesson 11)"""
    ip_pattern = re.compile(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}")
    all_ips: list[str] = []
    for entry in entries:
        ips = ip_pattern.findall(entry["message"])
        all_ips.extend(ips)
    return sorted(set(all_ips))


def get_message_length_stats(entries: list[LogEntry]) -> dict[str, Union[int, float]]:
    """Calculate message length statistics. (reduce — Lesson 10)"""
    if not entries:
        return {"min": 0, "max": 0, "avg": 0.0}

    lengths: list[int] = [len(e["message"]) for e in entries]
    total: int = reduce(lambda acc, x: acc + x, lengths, 0)

    return {
        "min": min(lengths),
        "max": max(lengths),
        "avg": round(total / len(lengths), 1),
    }


# ============================================
# EXPORT FUNCTIONS (Lesson 3)
# ============================================

def export_to_json(entries: list[LogEntry], filename: str) -> bool:
    """Export entries to a JSON file. (Lesson 3 — JSON files)"""
    try:
        # Convert datetime objects to strings for JSON serialization
        serializable: list[dict[str, str]] = [
            {k: str(v) for k, v in entry.items()}
            for entry in entries
        ]

        with open(filename, "w") as f:
            json.dump(serializable, f, indent=2)

        print(f"  Exported {len(entries)} entries to '{filename}'")
        return True

    except Exception as e:
        print(f"  [ERROR] Failed to export: {e}")
        return False


# ============================================
# DISPLAY FUNCTIONS
# ============================================

def print_separator(char: str = "=", length: int = 60) -> None:
    """Print a visual separator line."""
    print(char * length)


def print_header(title: str) -> None:
    """Print a formatted section header."""
    print()
    print_separator()
    print(f"  {title}")
    print_separator()


def display_entries(entries: list[LogEntry], max_display: int = 10) -> None:
    """Display log entries in a readable format."""
    for entry in entries[:max_display]:
        level_icon: str = {"ERROR": "[!]", "WARNING": "[~]", "INFO": "[i]"}.get(
            entry["level"], "[?]"
        )
        print(f"  {level_icon} {entry['date']} {entry['time']} | {entry['message']}")

    if len(entries) > max_display:
        print(f"  ... and {len(entries) - max_display} more entries")


# ============================================
# MAIN ANALYSIS (Putting it all together!)
# ============================================

@timer
@error_handler
def analyze_log_file(filename: str) -> Optional[dict]:
    """
    Main analysis function — reads, parses, and analyzes a log file.

    This function demonstrates EVERY Level 7 concept:
    - File I/O with context managers
    - Error handling and custom exceptions
    - Generators for lazy reading
    - Regex for parsing
    - Comprehensions for data transformation
    - map/filter/reduce for analysis
    - Decorators for timing and error handling
    - Type hints throughout
    """

    # ---- Step 1: Read and parse the file ----
    print_header("LOG FILE ANALYZER")
    print(f"  Analyzing: {filename}")

    entries: list[LogEntry] = parse_log_file(filename)
    print(f"  Parsed {len(entries)} log entries successfully.")

    if not entries:
        print("  No entries found. Exiting.")
        return None

    # ---- Step 2: Basic statistics ----
    print_header("SUMMARY STATISTICS")

    # Time range
    start_time, end_time = get_time_range(entries)
    print(f"  Time range: {start_time} to {end_time}")

    # Count by level (dict comprehension)
    level_counts: dict[str, int] = count_by_level(entries)
    print(f"\n  Entries by severity level:")
    for level, count in level_counts.items():
        bar: str = "#" * count
        percentage: float = (count / len(entries)) * 100
        print(f"    {level:10s} {count:3d} ({percentage:5.1f}%) {bar}")

    # Message length stats (reduce)
    msg_stats: dict[str, Union[int, float]] = get_message_length_stats(entries)
    print(f"\n  Message length: min={msg_stats['min']}, max={msg_stats['max']}, avg={msg_stats['avg']}")

    # ---- Step 3: Error details ----
    print_header("ERROR ENTRIES")

    errors: list[LogEntry] = filter_by_level(entries, "ERROR")
    if errors:
        display_entries(errors)
    else:
        print("  No errors found!")

    # ---- Step 4: Warning details ----
    print_header("WARNING ENTRIES")

    warnings: list[LogEntry] = filter_by_level(entries, "WARNING")
    if warnings:
        display_entries(warnings)
    else:
        print("  No warnings found!")

    # ---- Step 5: Hourly distribution ----
    print_header("HOURLY DISTRIBUTION")

    hourly: dict[str, int] = get_hourly_distribution(entries)
    for hour, count in hourly.items():
        bar = "#" * count
        print(f"    {hour}: {count:3d} {bar}")

    # ---- Step 6: IP addresses found ----
    print_header("IP ADDRESSES FOUND")

    ips: list[str] = extract_ips(entries)
    if ips:
        for ip in ips:
            # Find which messages reference this IP
            related: list[LogEntry] = search_entries(entries, re.escape(ip))
            print(f"    {ip:20s} (referenced in {len(related)} entries)")
    else:
        print("  No IP addresses found.")

    # ---- Step 7: Keyword search example ----
    print_header("KEYWORD SEARCH: 'user'")

    user_entries: list[LogEntry] = search_entries(entries, "user")
    if user_entries:
        display_entries(user_entries)
    else:
        print("  No entries found matching 'user'.")

    # ---- Step 8: Export results ----
    print_header("EXPORT")

    # Export errors to JSON
    output_file: str = "analysis_results.json"
    results: dict = {
        "file_analyzed": filename,
        "total_entries": len(entries),
        "level_counts": level_counts,
        "time_range": {"start": start_time, "end": end_time},
        "error_messages": [e["message"] for e in errors],
        "warning_messages": [w["message"] for w in warnings],
        "ip_addresses": ips,
    }

    # Export the summary
    try:
        with open(output_file, "w") as f:
            json.dump(results, f, indent=2)
        print(f"  Analysis summary exported to '{output_file}'")
    except Exception as e:
        print(f"  [ERROR] Could not export: {e}")

    # ---- Done! ----
    print_header("ANALYSIS COMPLETE")

    return results


# ============================================
# ENTRY POINT
# ============================================

if __name__ == "__main__":
    # Get the directory where this script lives
    script_dir: str = os.path.dirname(os.path.abspath(__file__))
    log_file: str = os.path.join(script_dir, "sample_log.txt")

    # Run the analysis
    results = analyze_log_file(log_file)

    if results:
        print(f"\n  Total entries analyzed: {results['total_entries']}")
        print(f"  Errors found: {len(results['error_messages'])}")
        print(f"  Warnings found: {len(results['warning_messages'])}")
        print(f"  Unique IPs: {len(results['ip_addresses'])}")

    # Test error handling with a nonexistent file
    print("\n\n--- Testing error handling with missing file ---")
    analyze_log_file("nonexistent_log.txt")

    # Clean up the exported file
    output_path = os.path.join(os.getcwd(), "analysis_results.json")
    if os.path.exists(output_path):
        # Show what was exported
        with open(output_path, "r") as f:
            exported = json.load(f)
        print(f"\n--- Exported JSON preview ---")
        print(f"  Keys: {list(exported.keys())}")
        print(f"  Error count: {len(exported['error_messages'])}")
        os.remove(output_path)
        print(f"  Cleaned up: {output_path}")
