import json, os
from datetime import datetime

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

def filter_price_history(records, target_variant):
    dates = []
    prices = []
    for record in records:
        if target_variant == record["subTypeName"] and record["marketPrice"] is not None:
            dates.append(datetime.strptime(record["date"], "%Y-%m-%d"))
            prices.append(record["marketPrice"])
    return dates, prices