import requests, json, os
from datetime import datetime
def download_price_data(url):
    data = None

    headers = {
        "User-Agent": "PokemonMarketAnalyzer/1.0"
    }

    try:
        response = requests.get(url, headers=headers, timeout=30)

        if response.status_code == 200:
            data = response.json()
        else:
            print(response.status_code)
    except requests.exceptions.RequestException as e:
        print("Download failed:", e)

    return data

def validate_price_data(data):
    valid = False
    if isinstance(data, dict) and data.get("success") is True and isinstance(data.get("results"), list) and len(data.get("results")) > 0:
        valid = True
    
    return valid

def generate_snapshot_path(date):
    filepath = f"data/raw/prices-{date}.json"
    return filepath

def save_price_data(data, filepath):
    with open(filepath, "w") as f:
        json.dump(data, f, indent=4)

    print("Saved to:", os.path.abspath(filepath))

def snapshot_exists(filepath):
    exists =  os.path.exists(filepath)
    return exists

def get_last_updated():
    url = "https://tcgcsv.com/last-updated.txt"
    date = None

    headers = {
        "User-Agent": "PokemonMarketAnalyzer/1.0"
    }

    try:
        response = requests.get(url, headers=headers, timeout=30)

        if response.status_code == 200:
            timestamp = response.text.strip()
            parsed_date = datetime.strptime(timestamp[:10], "%Y-%m-%d")
            date = parsed_date.strftime("%Y-%m-%d")
        else:
            print(response.status_code)
    except requests.exceptions.RequestException as e:
        print("Download failed:", e)
    except ValueError:
        print("Invalid timestamp format")

    return date

def main():
    url = "https://tcgcsv.com/tcgplayer/3/24269/prices"

    date = get_last_updated()

    if date is None:
        print("Unable to retrieve the last updated date")
        return

    filepath = generate_snapshot_path(date)

    if snapshot_exists(filepath) == True:
        print("File already exists")
        return

    data = download_price_data(url)

    if validate_price_data(data) == True:
        save_price_data(data, filepath)
    else:
        print("Error")

if __name__ == "__main__":
    main()



