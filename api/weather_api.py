import requests

from config import API_KEY

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"
REQUEST_TIMEOUT = 10


def _request(url: str, city: str) -> dict:
    if not API_KEY:
        return {"error": "OPENWEATHER_API_KEY is missing. Add it to your .env file."}

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "en",
    }

    try:
        response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)

        if response.status_code == 404:
            return {"error": "City not found. Check the city name and try again."}
        if response.status_code == 401:
            return {"error": "Invalid OpenWeather API key."}
        if response.status_code == 429:
            return {"error": "OpenWeather API rate limit reached. Try again later."}

        response.raise_for_status()

        try:
            payload = response.json()
        except ValueError:
            return {"error": "The weather service returned an invalid response."}

        if not isinstance(payload, dict):
            return {"error": "Unexpected response from the weather service."}

        return payload

    except requests.exceptions.Timeout:
        return {"error": "The request timed out. Try again."}
    except requests.exceptions.ConnectionError:
        return {"error": "Could not connect. Check your internet connection."}
    except requests.exceptions.HTTPError as exc:
        status = exc.response.status_code if exc.response is not None else "unknown"
        return {"error": f"Weather service HTTP error ({status})."}
    except requests.exceptions.RequestException as exc:
        return {"error": f"Weather request failed: {exc}"}


def get_weather(city: str) -> dict:
    return _request(BASE_URL, city.strip())


def get_forecast(city: str) -> dict:
    return _request(FORECAST_URL, city.strip())
