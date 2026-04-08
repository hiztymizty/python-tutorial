# ============================================
# Level 8 Capstone: Weather App
# ============================================
# A command-line weather app that fetches real weather data,
# displays it nicely, and caches results in a local JSON file.
#
# Uses: requests, json, os, pathlib, datetime, dotenv
# API:  wttr.in (free, no API key needed)
#
# Run: python main.py
# ============================================

import requests
import json
import os
from pathlib import Path
from datetime import datetime, timedelta

# Try to load .env file (optional)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # python-dotenv not installed, that's fine


# ---- Configuration ----
APP_NAME = os.getenv("APP_NAME", "Weather App")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"
CACHE_TTL = int(os.getenv("CACHE_TTL", "600"))   # 600 seconds = 10 minutes
UNITS = os.getenv("UNITS", "metric")               # "metric" or "imperial"

CACHE_DIR = Path(__file__).parent / "cache"
CACHE_FILE = CACHE_DIR / "weather_cache.json"
WTTR_BASE_URL = "https://wttr.in"


# ---- Cache System ----

def load_cache():
    """Load the cache file. Returns a dict or empty dict if no cache."""
    if CACHE_FILE.exists():
        try:
            with open(CACHE_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}
    return {}


def save_cache(cache):
    """Save the cache dict to the cache file."""
    CACHE_DIR.mkdir(exist_ok=True)
    with open(CACHE_FILE, "w") as f:
        json.dump(cache, f, indent=2)


def get_cached_weather(city):
    """
    Check if we have cached weather data for a city.
    Returns the cached data if it's fresh (less than CACHE_TTL seconds old).
    Returns None if cache is stale or missing.
    """
    cache = load_cache()
    city_key = city.lower().strip()

    if city_key in cache:
        cached_entry = cache[city_key]
        cached_time = datetime.fromisoformat(cached_entry["timestamp"])
        age = (datetime.now() - cached_time).total_seconds()

        if age < CACHE_TTL:
            if DEBUG:
                print(f"  [DEBUG] Cache hit for '{city}' (age: {age:.0f}s)")
            return cached_entry["data"]
        else:
            if DEBUG:
                print(f"  [DEBUG] Cache expired for '{city}' (age: {age:.0f}s)")

    return None


def cache_weather(city, data):
    """Store weather data in the cache with a timestamp."""
    cache = load_cache()
    city_key = city.lower().strip()
    cache[city_key] = {
        "timestamp": datetime.now().isoformat(),
        "data": data,
    }
    save_cache(cache)
    if DEBUG:
        print(f"  [DEBUG] Cached weather for '{city}'")


# ---- API Fetching ----

def fetch_weather(city):
    """
    Fetch weather data from wttr.in for a given city.

    Returns a dictionary with weather info, or None on failure.
    Checks cache first before making an API call.
    """
    # Check cache first
    cached = get_cached_weather(city)
    if cached:
        cached["from_cache"] = True
        return cached

    # Build the API URL
    # format=j1 returns JSON data
    url = f"{WTTR_BASE_URL}/{city}"
    params = {"format": "j1"}

    try:
        if DEBUG:
            print(f"  [DEBUG] Fetching: {url}")

        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()

        raw_data = response.json()

        # Parse the response into a cleaner format
        weather = parse_weather_data(raw_data, city)

        if weather:
            # Cache the result
            cache_weather(city, weather)
            weather["from_cache"] = False

        return weather

    except requests.exceptions.HTTPError as e:
        if response.status_code == 404:
            print(f"  Error: City '{city}' not found.")
        else:
            print(f"  Error: HTTP {response.status_code} -- {e}")
        return None
    except requests.exceptions.ConnectionError:
        print("  Error: No internet connection.")
        print("  Tip: Check your network and try again.")
        return None
    except requests.exceptions.Timeout:
        print("  Error: Request timed out. The server might be busy.")
        return None
    except requests.exceptions.RequestException as e:
        print(f"  Error: {e}")
        return None
    except (KeyError, IndexError, json.JSONDecodeError) as e:
        print(f"  Error parsing weather data: {e}")
        return None


def parse_weather_data(raw_data, city):
    """
    Parse the raw wttr.in JSON response into a clean dictionary.

    The wttr.in JSON format (j1) has a complex structure.
    We extract the most useful fields.
    """
    try:
        current = raw_data["current_condition"][0]

        # Get location info
        area = raw_data.get("nearest_area", [{}])[0]
        area_name = area.get("areaName", [{}])[0].get("value", city)
        country = area.get("country", [{}])[0].get("value", "Unknown")

        weather = {
            "city": area_name,
            "country": country,
            "query": city,
            "temp_c": current.get("temp_C", "N/A"),
            "temp_f": current.get("temp_F", "N/A"),
            "feels_like_c": current.get("FeelsLikeC", "N/A"),
            "feels_like_f": current.get("FeelsLikeF", "N/A"),
            "description": current.get("weatherDesc", [{}])[0].get("value", "Unknown"),
            "humidity": current.get("humidity", "N/A"),
            "wind_speed_kmph": current.get("windspeedKmph", "N/A"),
            "wind_speed_mph": current.get("windspeedMiles", "N/A"),
            "wind_direction": current.get("winddir16Point", "N/A"),
            "pressure_mb": current.get("pressure", "N/A"),
            "visibility_km": current.get("visibility", "N/A"),
            "uv_index": current.get("uvIndex", "N/A"),
            "cloud_cover": current.get("cloudcover", "N/A"),
            "observation_time": current.get("observation_time", "N/A"),
        }

        # Parse forecast (next 3 days)
        forecast = []
        for day_data in raw_data.get("weather", [])[:3]:
            day = {
                "date": day_data.get("date", "N/A"),
                "max_temp_c": day_data.get("maxtempC", "N/A"),
                "min_temp_c": day_data.get("mintempC", "N/A"),
                "max_temp_f": day_data.get("maxtempF", "N/A"),
                "min_temp_f": day_data.get("mintempF", "N/A"),
                "description": day_data.get("hourly", [{}])[4].get(
                    "weatherDesc", [{}]
                )[0].get("value", "Unknown")
                if len(day_data.get("hourly", [])) > 4
                else "Unknown",
            }
            forecast.append(day)

        weather["forecast"] = forecast
        return weather

    except (KeyError, IndexError, TypeError) as e:
        if DEBUG:
            print(f"  [DEBUG] Parse error: {e}")
        return None


# ---- Display ----

def display_weather(weather):
    """Display weather data in a nicely formatted way."""
    if not weather:
        print("  No weather data to display.")
        return

    city = weather.get("city", "Unknown")
    country = weather.get("country", "")
    location = f"{city}, {country}" if country else city

    # Choose units
    if UNITS == "imperial":
        temp = f"{weather['temp_f']}F"
        feels = f"{weather['feels_like_f']}F"
        wind = f"{weather['wind_speed_mph']} mph"
    else:
        temp = f"{weather['temp_c']}C"
        feels = f"{weather['feels_like_c']}C"
        wind = f"{weather['wind_speed_kmph']} km/h"

    source = "cached" if weather.get("from_cache") else "live"

    print()
    print(f"  Weather for {location}")
    print(f"  {'-' * (len(location) + 12)}")
    print(f"  Temperature:  {temp}")
    print(f"  Feels like:   {feels}")
    print(f"  Description:  {weather.get('description', 'N/A')}")
    print(f"  Humidity:     {weather.get('humidity', 'N/A')}%")
    print(f"  Wind:         {wind} {weather.get('wind_direction', '')}")
    print(f"  UV Index:     {weather.get('uv_index', 'N/A')}")
    print(f"  Visibility:   {weather.get('visibility_km', 'N/A')} km")
    print(f"  Cloud cover:  {weather.get('cloud_cover', 'N/A')}%")
    print(f"  {'-' * (len(location) + 12)}")
    print(f"  Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  Source: wttr.in ({source})")


def display_forecast(weather):
    """Display the 3-day forecast."""
    forecast = weather.get("forecast", [])
    if not forecast:
        print("  No forecast data available.")
        return

    print()
    print("  3-Day Forecast:")
    print(f"  {'Date':<12} {'High':>6} {'Low':>6}  {'Description'}")
    print(f"  {'-'*50}")

    for day in forecast:
        date_str = day.get("date", "N/A")
        if UNITS == "imperial":
            high = f"{day['max_temp_f']}F"
            low = f"{day['min_temp_f']}F"
        else:
            high = f"{day['max_temp_c']}C"
            low = f"{day['min_temp_c']}C"
        desc = day.get("description", "N/A")

        # Try to format the date nicely
        try:
            d = datetime.strptime(date_str, "%Y-%m-%d")
            date_str = d.strftime("%a %b %d")
        except ValueError:
            pass

        print(f"  {date_str:<12} {high:>6} {low:>6}  {desc}")


# ---- Main Application ----

def clear_cache():
    """Clear all cached weather data."""
    if CACHE_FILE.exists():
        CACHE_FILE.unlink()
        print("  Cache cleared!")
    else:
        print("  No cache to clear.")


def show_help():
    """Show available commands."""
    print("""
  Commands:
    <city name>    -- Get weather for a city (e.g., "London")
    forecast       -- Show 3-day forecast for the last city
    cache clear    -- Clear the weather cache
    units          -- Toggle between metric and imperial
    help           -- Show this help message
    quit / exit    -- Exit the app
""")


def main():
    """Main application loop."""
    global UNITS

    print("=" * 45)
    print(f"  {APP_NAME}")
    print("=" * 45)
    print("  Type a city name to get the weather.")
    print("  Type 'help' for more commands.")

    last_weather = None

    while True:
        print()
        try:
            user_input = input("  Enter city (or 'quit'): ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n  Goodbye!")
            break

        if not user_input:
            continue

        command = user_input.lower()

        if command in ("quit", "exit", "q"):
            print("  Goodbye!")
            break

        elif command == "help":
            show_help()

        elif command == "cache clear":
            clear_cache()

        elif command == "units":
            UNITS = "imperial" if UNITS == "metric" else "metric"
            print(f"  Switched to {UNITS} units.")
            if last_weather:
                display_weather(last_weather)

        elif command == "forecast":
            if last_weather:
                display_forecast(last_weather)
            else:
                print("  No weather data yet. Search for a city first!")

        else:
            # Treat input as a city name
            weather = fetch_weather(user_input)
            if weather:
                last_weather = weather
                display_weather(weather)
                display_forecast(weather)


if __name__ == "__main__":
    main()
