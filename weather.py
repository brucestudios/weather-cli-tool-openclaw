#!/usr/bin/env python3
"""
weather-cli: A simple command-line tool to get weather information.

Usage:
    weather.py [location]

If no location is provided, it defaults to the current location (based on IP).
"""

import sys
import urllib.request
import urllib.error

def get_weather(location=""):
    """Fetch weather from wttr.in for the given location."""
    # wttr.in format: https://wttr.in/:location?format=3
    # format=3 gives a compact one-line output: "Location: +Temperature +Weather condition"
    url = f"http://wttr.in/{location}?format=3" if location else "http://wttr.in/?format=3"
    try:
        with urllib.request.urlopen(url) as response:
            return response.read().decode('utf-8').strip()
    except urllib.error.URLError as e:
        return f"Error fetching weather: {e}"

def main():
    # Get location from command line argument, if provided
    location = sys.argv[1] if len(sys.argv) > 1 else ""
    weather_info = get_weather(location)
    print(weather_info)

if __name__ == "__main__":
    main()