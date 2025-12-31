from api_client import fetch_data
from data_loader import load_and_process_data
from data_analyzer import analyze_data
from visualizer import create_charts
from report_generator import generate_report

def main():
    print("\nSmart Data Intelligence Dashboard\n")

    fetch_data()
    df = load_and_process_data()
    insights = analyze_data(df)
    create_charts(df)
    generate_report(insights)

    print("\n✅ Dashboard execution completed successfully")

if __name__ == "__main__":
    main()
