import requests
from config import API_KEY


BASE_URL = "https://api.openweathermap.org/data/2.5/weather?"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast?"


def get_weather(city):

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "en"
    }

    try:
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=10
        )

        data = response.json()

        if response.status_code == 404:
            return {
                "error": "City not found"
            }

        if response.status_code == 401:
            return {
                "error": "Invalid API Key"
            }

        response.raise_for_status()

        return data

    except requests.exceptions.Timeout:
        return {
            "error": "Connection timeout"
        }

    except requests.exceptions.ConnectionError:
        return {
            "error": "No internet connection"
        }

    except Exception as e:
        return {
            "error": str(e)
        }
    
def get_forecast(city):

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "en"
    }

    try:
        response = requests.get(
            FORECAST_URL,
            params=params,
            timeout=10
        )

        data = response.json()

        if response.status_code == 404:
            return {"error": "City not found"}

        if response.status_code == 401:
            return {"error": "Invalid API Key"}

        response.raise_for_status()

        return data

    except requests.exceptions.Timeout:
        return {"error": "Connection timeout"}

    except requests.exceptions.ConnectionError:
        return {"error": "No internet connection"}

    except Exception as e:
        return {"error": str(e)}