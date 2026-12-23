
import requests
import json
from crewai.tools import tool


@tool("Get destination weather")
def get_weather(location: str) -> str:
    """
    Retrieve current weather and a three-day forecast
    for a given city or destination.

    Input example: Tokyo, Japan
    """

    try:
        # Step 1: Find the destination coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_params = {
            "name": location,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        geo_response = requests.get(
            geo_url,
            params=geo_params,
            timeout=20
        )
        geo_response.raise_for_status()

        geo_data = geo_response.json()

        if not geo_data.get("results"):
            return f"Location not found: {location}"

        place = geo_data["results"][0]

        latitude = place["latitude"]
        longitude = place["longitude"]

        # Step 2: Retrieve weather information
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": (
                "temperature_2m,"
                "relative_humidity_2m,"
                "apparent_temperature,"
                "precipitation,"
                "wind_speed_10m,"
                "weather_code"
            ),
            "daily": (
                "temperature_2m_max,"
                "temperature_2m_min,"
                "precipitation_probability_max,"
                "weather_code"
            ),
            "forecast_days": 3,
            "timezone": "auto"
        }

        weather_response = requests.get(
            weather_url,
            params=weather_params,
            timeout=20
        )
        weather_response.raise_for_status()

        data = weather_response.json()

        # Step 3: Prepare the result
        result = {
            "destination": place["name"],
            "country": place.get("country", "Unknown"),
            "timezone": data.get("timezone"),
            "current_weather": data.get("current"),
            "three_day_forecast": data.get("daily")
        }

        return json.dumps(result, indent=2)

    except requests.RequestException as e:
        return f"Weather API connection error: {str(e)}"

    except Exception as e:
        return f"Weather tool error: {str(e)}"
