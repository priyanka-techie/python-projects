def analyze_data(df):
    print("Analyzing data...")

    insights = {}

    insights["average_price"] = round(df["price"].mean(), 2)
    insights["highest_priced_category"] = (
        df.groupby("category")["price"].mean().idxmax()
    )
    insights["top_rated_category"] = (
        df.groupby("category")["rating_rate"].mean().idxmax()
    )

    return insights
