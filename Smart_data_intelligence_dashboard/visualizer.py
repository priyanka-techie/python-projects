import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHART_DIR = os.path.join(BASE_DIR, "reports", "charts")

def create_charts(df):
    print("Creating charts...")
    os.makedirs(CHART_DIR, exist_ok=True)

    # Average price per category
    category_price = df.groupby("category")["price"].mean()

    plt.figure(figsize=(8, 5))
    category_price.plot(kind="bar")
    plt.title("Average Price per Category")
    plt.ylabel("Price")
    plt.tight_layout()

    chart_path = os.path.join(CHART_DIR, "avg_price_per_category.png")
    plt.savefig(chart_path)
    plt.close()

    print("📊 Charts saved successfully")


