class WeatherAnalyzer:

    @staticmethod
    def analyze(data):

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]
        condition = data["weather"][0]["main"]

        # Feels Like
        feels = f"{data['main']['feels_like']:.1f}°C"

        # Recommendation
        if condition == "Rain":
            recommendation = "Take an umbrella ☔"
        elif temp >= 35:
            recommendation = "Avoid direct sunlight ☀️"
        elif temp <= 5:
            recommendation = "Wear warm clothes 🧥"
        else:
            recommendation = "Weather is comfortable 🙂"

        # Wind
        if wind >= 10:
            wind_text = "Strong"
        elif wind >= 5:
            wind_text = "Moderate"
        else:
            wind_text = "Light"

        # Summary
        summary = f"{condition} | {temp}°C | Humidity {humidity}%"

        return {
            "feels": feels,
            "recommendation": recommendation,
            "wind": wind_text,
            "summary": summary
        }