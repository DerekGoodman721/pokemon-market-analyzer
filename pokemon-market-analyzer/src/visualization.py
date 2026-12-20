import matplotlib.pyplot as plt

def plot_price_history(dates, prices, target_name, target_variant):
    plt.plot(dates, prices, marker="o")
    plt.xlabel("Date")
    plt.ylabel("Market Price")
    plt.title(f"{target_name} ({target_variant}) - Historical Market Price")
    plt.show()

def plot_comparison(comparison_data):
    for card in comparison_data:
        plt.plot(card["dates"], card["prices"], marker="o", label=f"{card['name']} ({card['variant']}")
    plt.xlabel("Date")
    plt.ylabel("Market Price")
    plt.title("Pokemon Card Price Comparison")
    plt.legend()
    plt.show()
