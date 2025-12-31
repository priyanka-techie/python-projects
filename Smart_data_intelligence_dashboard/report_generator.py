import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REPORT_DIR = os.path.join(BASE_DIR, "reports")
REPORT_FILE = os.path.join(REPORT_DIR, "summary_report.txt")

def generate_report(insights):
    os.makedirs(REPORT_DIR, exist_ok=True)

    with open(REPORT_FILE, "w") as f:
        f.write("SMART DATA INTELLIGENCE DASHBOARD REPORT\n\n")
        for key, value in insights.items():
            f.write(f"{key.replace('_',' ').title()}: {value}\n")

    print("📄 Summary report generated")
