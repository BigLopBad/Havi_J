import csv
import os
import matplotlib.pyplot as plt


FILE = "data/weather_history.csv"


def save_weather(data):

    file_exists = os.path.exists(FILE)

    with open(
        FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as f:

        writer = csv.writer(f)

        if not file_exists:

            writer.writerow([
                "City",
                "Temperature",
                "Humidity",
                "Pressure",
                "Wind",
                "Condition"
            ])

        writer.writerow([

            data["name"],

            data["main"]["temp"],

            data["main"]["humidity"],

            data["main"]["pressure"],

            data["wind"]["speed"],

            data["weather"][0]["main"]

        ])

def plot_temperature(history):

    x = list(range(len(history)))
    y = [item["temp"] for item in history]

    plt.figure(figsize=(8,4))
    plt.plot(x, y)

    plt.title("Temperature History")
    plt.xlabel("Search")
    plt.ylabel("°C")

    plt.grid(True)

    plt.show()