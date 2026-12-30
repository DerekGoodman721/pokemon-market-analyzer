import json, os
from datetime import datetime
import pandas as pd

def load_products(file_path):
    with open(file_path, "r") as f:
        products = json.load(f)
    product_df = pd.DataFrame(products["results"])
    return product_df

def find_product(products, target_name):
    product = None
    filtered_df = products[products["name"].str.lower().str.strip() == target_name.lower().strip()]
    if not filtered_df.empty:
        product = filtered_df.iloc[0]
    return product


def load_price_history(files, target_id):
    all_frames = []    

    for file in files:
        date = os.path.basename(file)
        date = date.replace("prices-", "")
        date = date.replace(".json", "")

        with open(file, "r") as f:
            data = json.load(f)

        records = pd.DataFrame(data["results"])

        if not records.empty:
            records["date"] = date
            all_frames.append(records)

    if len(all_frames) == 0:
        return pd.DataFrame(columns=["productId", "subTypeName", "marketPrice","date"]), []

    historical_df = pd.concat(all_frames, ignore_index=True)
    records = historical_df[historical_df["productId"] == target_id]
    available_variants = sorted(records["subTypeName"].unique())
    return records, available_variants

def filter_price_history(records, target_variant):
    records = records[records["subTypeName"] == target_variant]
    records = records.dropna(subset=["marketPrice"])
    records = records.sort_values("date")

    dates = pd.to_datetime(records["date"]).tolist()
    prices = records["marketPrice"].tolist()

    return dates, prices

def get_card_history(products, files, target_name, target_variant):
    product = find_product(products, target_name)

    if product is None:
        return None

    target_id = product["productId"]
    target_name = product["name"]
   
    records, available_variants = load_price_history(files, target_id)
    if target_variant not in available_variants:
        return None
    
    dates, prices = filter_price_history(records, target_variant)
    if len(prices) == 0:
        return None

    card_info = {
        "productId": target_id,
        "name": target_name,
        "variant": target_variant,
        "dates": dates,
        "prices": prices
    }
    return card_info
