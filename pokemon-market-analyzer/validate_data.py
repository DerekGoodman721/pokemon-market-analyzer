import json
from pathlib import Path
from collections import Counter

RAW = Path(__file__).parent / "data" / "raw"


def load_records(filename):
    with (RAW / filename).open(encoding="utf-8-sig") as file:
        content = json.load(file)

    # Accept either a response containing "results" or a plain list.
    records = content["results"] if isinstance(content, dict) else content

    if not isinstance(records, list):
        raise ValueError(f"{filename}: expected a list of records")

    print(f"{filename}: {len(records)} records loaded")
    return records


def main():
    sets = load_records("sets.json")
    products = load_records("products-24269.json")

    set_ids = {record["groupId"] for record in sets}
    product_ids = {record["productId"] for record in products}

    print(f"\nDestined Rivals found in sets: {24269 in set_ids}")
    print(f"Ethan's Slugma found in products: {630810 in product_ids}")

    wrong_set = sum(p.get("groupId") != 24269 for p in products)
    duplicate_products = len(products) - len(product_ids)

    print(f"Products with an unexpected set ID: {wrong_set}")
    print(f"Duplicate product IDs: {duplicate_products}")

    for date in ["2026-10-01", "2026-11-05"]:
        prices = load_records(f"prices-{date}.json")

        keys = Counter(
            (p["productId"], p.get("subTypeName"))
            for p in prices
        )

        duplicates = sum(count - 1 for count in keys.values())
        unmatched = sum(p["productId"] not in product_ids for p in prices)
        missing = sum(p.get("marketPrice") is None for p in prices)

        print(f"\nChecks for {date}:")
        print(f"  Duplicate product/variant records: {duplicates}")
        print(f"  Prices without matching products: {unmatched}")
        print(f"  Records missing market prices: {missing}")

        for price in prices:
            if price["productId"] == 630810:
                print(
                    f"  Ethan's Slugma — {price.get('subTypeName')}: "
                    f"{price.get('marketPrice')}"
                )


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"\nValidation stopped: {error}")