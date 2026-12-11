
from fastapi import FastAPI
import time

app = FastAPI(
    title="TachyonPulse",
    description="Python Performance Monitoring System",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to TachyonPulse",
        "status": "Running"
    }

@app.get("/slow")
def slow_api():
    time.sleep(2)

    return {
        "message": "Slow API completed",
        "delay": "2 seconds"
    }
