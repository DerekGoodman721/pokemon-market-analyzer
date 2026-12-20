import json, glob, os
import matplotlib.pyplot as plt
from datetime import datetime

target_id = None

def load_products(file_path):
    with open(file_path, "r") as f:
        products = json.load(f)
    return products

def find_product(products, target_name):
    product = None

    for result in products["results"]:
        if target_name.lower().strip() == result["name"].lower().strip():
            product = result
            break
    return product

products = load_products("data/raw/products-24269.json")
target_name = input("Enter a Pokemon card name: ")
product = find_product(products, target_name)

if product is None:
    print("Product not found")
    exit()

target_id = product["productId"]
target_name = product["name"]

print(target_name, target_id)

files = sorted(glob.glob("data/raw/prices-*.json"))

def load_price_history(files, target_id):
    records = []
    available_variants = set()

    for file in files:

        date = os.path.basename(file)
        date = date.replace("prices-", "")
        date = date.replace(".json", "")

        with open(file, "r") as f:
            data = json.load(f)

            for card in data["results"]:
                if card["productId"] == target_id:
                    available_variants.add(card["subTypeName"])
                    records.append({
                        "date": date,
                        "productId": card["productId"],
                        "subTypeName": card["subTypeName"],
                        "marketPrice": card["marketPrice"]
                    })

    available_variants = sorted(available_variants)

    return records, available_variants

records, available_variants = load_price_history(files, target_id)
print(available_variants)

target_variant = input("Enter a variant: ")
matched_variant = None

for variant in available_variants:
    if target_variant.lower().strip() == variant.lower().strip():
        matched_variant = variant
        break

if matched_variant is None:
    print("Variant not found")
    exit()

target_variant = matched_variant

def filter_price_history(records, target_variant):
    dates = []
    prices = []
    for record in records:
        if target_variant == record["subTypeName"] and record["marketPrice"] is not None:
            dates.append(datetime.strptime(record["date"], "%Y-%m-%d"))
            prices.append(record["marketPrice"])
    return dates, prices

dates, prices = filter_price_history(records, target_variant)
if len(prices) == 0:
    print("No historical market prices availible")
    exit()

def calculate_analytics(prices):
    average_market_price = sum(prices)/len(prices)
    minimum_market_price = min(prices)
    maximum_market_price = max(prices)
    earliest_market_price = prices[0]
    latest_market_price = prices[-1]
    absolute_price_change = latest_market_price - earliest_market_price
    number_of_observations = len(prices)

    if earliest_market_price == 0:
        percentage_price_change = None
    else:
        percentage_price_change = (absolute_price_change / earliest_market_price) * 100

    analytics = {
        "average_price": average_market_price,
        "minimum_price": minimum_market_price,
        "maximum_price": maximum_market_price,
        "latest_price": latest_market_price,
        "absolute_change": absolute_price_change,
        "percentage_change": percentage_price_change,
        "observations": number_of_observations
    }
    return analytics

analytics = calculate_analytics(prices)
print(analytics)

def plot_price_history(dates, prices, target_name, target_variant):
    plt.plot(dates, prices, marker="o")
    plt.xlabel("Date")
    plt.ylabel("Market Price")
    plt.title(f"{target_name} ({target_variant}) - Historical Market Price")
    plt.show()

plot_price_history(dates, prices, target_name, target_variant)
