import json
import os
from fastapi import APIRouter

router = APIRouter(prefix="/api/metrics", tags=["Metrics"])

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "fitbit_mock.json")
OUTPUT_PATH = os.path.join(BASE_DIR, "data", "metrics.json")

@router.get("/")
def get_metrics():
    try:
        with open(DATA_PATH, "r", encoding="utf-8", errors="ignore") as f:
            data = json.load(f)

        insights = data.get("insights", [])
        metrics = {}

        for item in insights:
            cat = item.get("category")
            val = str(item.get("value", "")).strip()
            
            try:
                if "h" in val and "m" in val:
                    h, m = val.split("h")
                    h = float(h.strip())
                    m = float(m.replace("m", "").strip())
                    metrics[cat] = round(h + m / 60, 2)
                elif "bpm" in val.lower():
                    metrics[cat] = float(val.lower().replace("bpm", "").strip())
                elif "steps" in val.lower():
                    metrics[cat] = float(val.lower().replace("steps", "").strip())
                elif "%" in val:
                    metrics[cat] = float(val.replace("%", "").replace("+", "").strip())
                elif "l" in val.lower():
                    metrics[cat] = float(val.lower().replace("l", "").strip())
                elif any(ch.isdigit() for ch in val):
                    metrics[cat] = float(''.join(ch for ch in val if (ch.isdigit() or ch == ".")))
                else:
                    metrics[cat] = None
            except (ValueError, AttributeError):
                metrics[cat] = None

        # ✅ Convert dict → list of objects for frontend compatibility
        metrics_list = [
            {"name": k, "value": v} for k, v in metrics.items()
        ]

        with open(OUTPUT_PATH, "w") as f:
            json.dump({"metrics": metrics_list}, f, indent=2)

        return {"metrics": metrics_list}

    except Exception as e:
        return {"error": str(e)}
