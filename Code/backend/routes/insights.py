from fastapi import APIRouter
from datetime import datetime
import json
from services.ai_service import get_time_based_insight

router = APIRouter(prefix="/api", tags=["Insights"])

@router.get("/insight")
def health_insight():
    insight = get_time_based_insight()
    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "insight": insight
    }



@router.get("/insights")
def get_insights():
    with open("data/fitbit_mock.json", "r", encoding="utf-8", errors="ignore") as file:
        data = json.load(file)
    
    return {"insights": data["insights"]}