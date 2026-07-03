import requests

# get weather function
def get_weather(city):

    # Get latitude and longitude
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"

    # Make a request to the geocoding API
    geo = requests.get(url).json()

    # Check if the location was found
    if "results" not in geo:
        return "Location not found"

    # Get latitude and longitude
    lat = geo["results"][0]["latitude"]
    lon = geo["results"][0]["longitude"]

    # Build the weather API URL
    weather_url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}"
        f"&longitude={lon}"
        f"&current=temperature_2m,rain"
    )

    # Make a request to the weather API
    weather = requests.get(weather_url).json()

    # Check if the weather data is available
    if "current" not in weather:
        return "Weather data not found"

    return weather["current"]