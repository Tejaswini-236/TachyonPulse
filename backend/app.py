
from fastapi import FastAPI
import time
from backend.system_monitor import get_system_metrics
from backend.process_monitor import get_running_processes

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

@app.get("/processes")
def processes_api():
    processes = get_running_processes()

    return {
        "total_processes": len(processes),
        "processes": processes
    }

@app.get("/system-metrics")
def system_metrics_api():

    metrics = get_system_metrics()

    return {
        "status": "success",
        "system_metrics": metrics
    }
