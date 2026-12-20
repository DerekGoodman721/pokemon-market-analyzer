import matplotlib.pyplot as plt

def plot_price_history(dates, prices, target_name, target_variant):
    plt.plot(dates, prices, marker="o")
    plt.xlabel("Date")
    plt.ylabel("Market Price")
    plt.title(f"{target_name} ({target_variant}) - Historical Market Price")
    plt.show()