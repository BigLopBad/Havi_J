import matplotlib.pyplot as plt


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