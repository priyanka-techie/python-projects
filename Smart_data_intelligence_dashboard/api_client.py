import requests
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
RAW_FILE = os.path.join(DATA_DIR, "raw_data.json")

def fetch_data():
    url = "https://fakestoreapi.com/products"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        os.makedirs(DATA_DIR, exist_ok=True)

        with open(RAW_FILE, "w") as f:
            json.dump(data, f, indent=4)

        print(" Data fetched and saved to raw_data.json")
    else:
        print("Failed to fetch data")

if __name__ == "__main__":
    fetch_data()
