# Level 7 Capstone Project: Log File Analyzer

## Overview

Build a **Log File Analyzer** that reads server log files, parses entries
using regular expressions, filters by severity level, and outputs useful
statistics. This project ties together everything you learned in Level 7.

## What This Project Uses

| Skill                  | Where it's used                         |
|------------------------|-----------------------------------------|
| File reading/writing   | Reading log files, writing reports      |
| Context managers       | `with open(...)` for safe file handling |
| CSV/JSON               | Exporting results in different formats  |
| Error handling         | Handling missing files, bad data        |
| Custom exceptions      | `LogParseError` for malformed lines     |
| List comprehensions    | Filtering and transforming log entries  |
| Dict comprehensions    | Building statistics dictionaries        |
| Generators             | Lazy processing of large log files      |
| Decorators             | Timing the analysis, counting calls     |
| map/filter             | Transforming and filtering entries      |
| Regular expressions    | Parsing log line format                 |
| Type hints             | All functions have type annotations     |

## Log Format

Each line in the log file follows this format:

```
YYYY-MM-DD HH:MM:SS LEVEL Message text here
```

Example:
```
2025-01-15 08:00:01 INFO Server started successfully on port 8080
2025-01-15 08:03:45 ERROR Failed to send email: Connection timeout
```

## How to Run

```bash
python main.py
```

The program will:
1. Read `sample_log.txt`
2. Parse each line into structured data
3. Display statistics (counts per severity level)
4. Show all ERROR entries
5. Export results to JSON

## Challenges to Extend

Once you have the basic version working, try these extensions:

- **Search by keyword**: Find all entries containing a specific word
- **Date range filter**: Show only entries between two timestamps
- **Export to CSV**: Add CSV export alongside JSON
- **Multiple files**: Analyze multiple log files and combine results
- **Real-time monitoring**: Use a generator to watch a log file for new entries
- **Custom severity filter**: Let the user choose which levels to display
