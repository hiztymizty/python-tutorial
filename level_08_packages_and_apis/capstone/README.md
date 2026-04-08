# Level 8 Capstone Project: Weather App

## Overview

Build a command-line weather application that fetches current weather
data, displays it in a formatted way, and caches results locally.

This project combines everything you learned in Level 8:
- **Virtual environments** (Lesson 1) -- run this in a venv
- **pip** (Lesson 2) -- install required packages
- **requests** (Lesson 3) -- fetch weather data from an API
- **JSON** (Lesson 4) -- parse API responses and cache data
- **APIs** (Lesson 5) -- work with the wttr.in weather API
- **os/pathlib** (Lesson 6) -- manage cache files
- **datetime** (Lesson 7) -- timestamp cache entries
- **Environment variables** (Lesson 8) -- optional API key config
- **Async** (Lesson 9) -- bonus: fetch multiple cities concurrently

## The API: wttr.in

We use [wttr.in](https://wttr.in) -- a free weather API that requires
NO API key. Perfect for learning!

**Endpoint:** `https://wttr.in/{city}?format=j1`

This returns JSON weather data for any city.

## Features to Build

### Core Features
1. **Ask the user for a city name**
2. **Fetch weather data** from wttr.in
3. **Display formatted results:**
   - Current temperature
   - Weather description
   - Humidity and wind speed
   - "Feels like" temperature
4. **Cache results** in a local JSON file
5. **Check cache first** -- if data is less than 10 minutes old, use cache
6. **Handle errors** gracefully (no internet, invalid city, etc.)

### Bonus Features
- Fetch weather for multiple cities at once
- Show a 3-day forecast
- Color-coded temperature display
- Save favorite cities
- Unit conversion (Celsius/Fahrenheit)

## How to Run

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 2. Install dependencies
pip install requests python-dotenv

# 3. (Optional) Copy .env.example to .env and configure
cp .env.example .env

# 4. Run the app
python main.py
```

## Example Output

```
========================================
  Weather App
========================================

Enter city name (or 'quit'): London

  Weather for London, United Kingdom
  ----------------------------------
  Temperature:  15°C (59°F)
  Feels like:   13°C
  Description:  Partly cloudy
  Humidity:     72%
  Wind:         15 km/h SW
  ----------------------------------
  Last updated: 2026-04-02 14:30:00
  Source: wttr.in (cached)

Enter city name (or 'quit'): quit
Goodbye!
```

## Project Structure

```
capstone/
  README.md          -- This file (instructions)
  main.py            -- The main application
  .env.example       -- Template for environment variables
```

## Tips

- Start with the simplest version: fetch and display.
- Add caching after the basic version works.
- Add error handling last (it's boring but important!).
- Test with real city names: London, Tokyo, New York, Paris.
- Test with fake city names to see how errors are handled.

Good luck! This is a real application you can keep using.
