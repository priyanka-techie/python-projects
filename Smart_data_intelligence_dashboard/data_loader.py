import json
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
RAW_FILE = os.path.join(DATA_DIR, "raw_data.json")
CSV_FILE = os.path.join(DATA_DIR, "processed_data.csv")

def load_and_process_data():
    print("🧹 Processing raw data...")

    with open(RAW_FILE, "r") as f:
        raw_data = json.load(f)

    df = pd.DataFrame(raw_data)

    # Keep only useful columns
    df = df[["title", "price", "category", "rating"]]

    # Expand rating column
    df["rating_rate"] = df["rating"].apply(lambda x: x["rate"])
    df["rating_count"] = df["rating"].apply(lambda x: x["count"])
    df.drop(columns=["rating"], inplace=True)

    df.to_csv(CSV_FILE, index=False)
    print("✅ Data processed & saved to CSV")

    return df
