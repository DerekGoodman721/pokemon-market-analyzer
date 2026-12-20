import glob
from src.visualization import plot_price_history
from src.data_loader import load_products, find_product, load_price_history, filter_price_history
from src.analytics import calculate_analytics

def main():
    products = load_products("data/raw/products-24269.json")
    target_name = input("Enter a Pokemon card name: ")
    product = find_product(products, target_name)

    if product is None:
        print("Product not found")
        return

    target_id = product["productId"]
    target_name = product["name"]

    print(target_name, target_id)

    files = sorted(glob.glob("data/raw/prices-*.json"))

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
        return

    target_variant = matched_variant

    dates, prices = filter_price_history(records, target_variant)
    if len(prices) == 0:
        print("No historical market prices availible")
        return

    analytics = calculate_analytics(prices)
    print(analytics)

    plot_price_history(dates, prices, target_name, target_variant)

if __name__ == "__main__":
    main()
