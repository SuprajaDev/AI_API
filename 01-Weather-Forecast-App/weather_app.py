
import requests

city = input("Enter city name: ")

print("Searching weather for:", city)

# Geocoding API
geo_url = "https://geocoding-api.open-meteo.com/v1/search"

params = {
    "name": city,
    "count": 1,
    "language": "en",
    "format": "json"
}

try:
    response = requests.get(geo_url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

except requests.exceptions.Timeout:
    print("Request timed out. Please try again.")
    exit()

except requests.exceptions.RequestException:
    print("Unable to connect to the API. Check your internet connection.")
    exit()

if not data.get("results"):
    print("City not found. Please enter a valid city name.")
    exit()

location = data["results"][0]

latitude = location["latitude"]
longitude = location["longitude"]

# Weather API
weather_url = "https://api.open-meteo.com/v1/forecast"

weather_params = {
    "latitude": latitude,
    "longitude": longitude,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    "temperature_unit": "celsius",
    "wind_speed_unit": "kmh"
}

try:
    weather_response = requests.get(
        weather_url,
        params=weather_params,
        timeout=10
    )

    weather_response.raise_for_status()
    weather_data = weather_response.json()

except requests.exceptions.Timeout:
    print("Weather API request timed out.")
    exit()

except requests.exceptions.RequestException:
    print("Unable to fetch weather information.")
    exit()

current_weather = weather_data["current"]

temperature = current_weather["temperature_2m"]
humidity = current_weather["relative_humidity_2m"]
wind_speed = current_weather["wind_speed_10m"]

# Display weather report
print("\n------ WEATHER REPORT ------")
print("City:", location["name"])
print("Country:", location["country"])
print("Temperature:", temperature, "°C")
print("Humidity:", humidity, "%")
print("Wind Speed:", wind_speed, "km/h")
