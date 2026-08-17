# Weather App 🌤️

A simple command-line weather application built with Python.

The user enters the name of a city, and the application uses the Open-Meteo API to find the city's coordinates and retrieve its current weather information.

## Features

- Get the city name from the user
- Find the city's latitude and longitude using the Open-Meteo Geocoding API
- Get current weather information using the Open-Meteo Weather API
- Display temperature, wind speed, wind direction, weather code, and time
- Process JSON responses from the APIs
- Save weather data to a JSON file
- Handle `KeyError` and `IndexError` using `try / except / else`

## How It Works

First, the application receives the city name from the user.

The city name is sent to the Open-Meteo Geocoding API, which provides the city's latitude and longitude.

These coordinates are then sent to the Open-Meteo Weather API to retrieve the current weather information.

The required information is extracted from the JSON response and displayed in the terminal.

The weather response is also saved in a separate JSON file using `json.dumps()` and `pathlib`.

## Example

```text
===== WEATHER APP =====

Enter city name: Berlin

name: Berlin
temperature: 28.4
windspeed: 11.5
winddirection: 240
weathercode: 1
time: 2026-08-17T12:00
