from fastapi import APIRouter

router = APIRouter(prefix="/api", tags=["Goals"])
goals=[
            {"id": 1, "goal": "Drink 2L water daily"},
            {"id": 2, "goal": "Walk 5,000 steps"},
            {"id": 3, "goal": "Sleep 7 hours minimum"},
]
@router.get("/goals")
def get_goals():
    return {"goals": goals}
