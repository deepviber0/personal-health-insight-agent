
import os
from fastapi import FastAPI
from routes import insights, goals, metrics
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="PHIA - Personal Health Insight Agent")


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  #default
        "http://localhost:8081",  # Alternative port
        "http://127.0.0.1:5173", 
        "http://127.0.0.1:8081"   # Also allow 127.0.0.1
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all routers
app.include_router(insights.router)
app.include_router(goals.router)
app.include_router(metrics.router)

# Base and mock directories
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MOCK_DIR = os.path.join(BASE_DIR, "data")

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to PHIA 🚀 - Your Personal Health Insight Agent"}
