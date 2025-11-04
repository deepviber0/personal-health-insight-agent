import json
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

INSIGHTS_FILE = os.path.join(DATA_DIR, "fitbit_mock.json")
METRICS_FILE = os.path.join(DATA_DIR, "metrics.json")

print("Data directory set to:", DATA_DIR)

def generate_metrics():
    print("Looking for insights file at:", INSIGHTS_FILE)
    
    
    with open(INSIGHTS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    metrics = []
    for item in data.get("insights", []):
        value_str = item.get("value", "")
        numeric_match = re.findall(r"[\d.]+", value_str)
        if numeric_match:
            numeric_value = float(numeric_match[0])
        else:
            numeric_value = 0
        metrics.append({
            "category": item.get("category", "Unknown"),
            "value": numeric_value
        })

  
    with open(METRICS_FILE, "w", encoding="utf-8") as f:
        json.dump({"metrics": metrics}, f, indent=2)

    print(" -- metrics.json updated successfully!")

if __name__ == "__main__":
    generate_metrics()
