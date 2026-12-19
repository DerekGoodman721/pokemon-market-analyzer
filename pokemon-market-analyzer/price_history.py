import json, glob, os
import matplotlib.pyplot as plt
from datetime import datetime

target_id = 630810
target_variant = "Normal"

files = sorted(glob.glob("data/raw/prices-*.json"))

records = []

for file in files:

    date = os.path.basename(file)
    date = date.replace("prices-", "")
    date = date.replace(".json", "")

    with open(file, "r") as f:
        data = json.load(f)

        for card in data["results"]:
            if card["productId"] == target_id and card["subTypeName"] == target_variant:
                records.append({
                    "date": date,
                    "productId": card["productId"],
                    "subTypeName": card["subTypeName"],
                    "marketPrice": card["marketPrice"]
                })

print(records)

dates = []
prices = []

for record in records:
    dates.append(datetime.strptime(record["date"], "%Y-%m-%d"))
    prices.append(record["marketPrice"])

# Generate historical price graph
plt.plot(dates, prices, marker="o")

plt.xlabel("Date")
plt.ylabel("Market Price")
plt.title("Ethan's Slugma - Historical Market Price")

plt.show()
