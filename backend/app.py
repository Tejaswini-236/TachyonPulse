
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import time

from backend.process_cache import (
    start_process_monitoring,
    stop_process_monitoring,
    get_cached_processes
)
from backend.background_monitor import (
    start_monitoring,
    stop_monitoring,
    get_latest_metrics,
    get_monitoring_status
)
from backend.process_monitor import get_running_processes
from backend.thread_dump import capture_thread_dumps
from backend.async_stack import capture_async_stacks, sample_worker
from backend.folded_stacks import build_folded_stacks
from backend.metrics_history import get_metrics_history
from backend.performance_analysis import calculate_performance_trends


@asynccontextmanager
async def lifespan(app: FastAPI):
    start_monitoring()
    start_process_monitoring()

    try:
        yield
    finally:
        stop_process_monitoring()
        stop_monitoring()


app = FastAPI(
    title="TachyonPulse",
    description="Python Performance Monitoring System",
    version="1.0.0",
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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
    processes = get_cached_processes()

    return {
        "total_processes": len(processes),
        "processes": processes
    }


@app.get("/system-metrics")
def system_metrics_api():
    metrics = get_latest_metrics()

    return {
        "status": "success",
        "system_metrics": metrics
    }


@app.get("/monitoring-status")
def monitoring_status_api():
    status = get_monitoring_status()

    return {
        "status": "success",
        "monitoring": status
    }


@app.get("/metrics-history")
def metrics_history():
    history = get_metrics_history()

    return {
        "status": "success",
        "total_records": len(history),
        "history": history
    }


@app.get("/performance-trends")
def performance_trends_api():
    return calculate_performance_trends()


@app.get("/thread-dumps")
def thread_dumps_api():
    dumps = capture_thread_dumps()

    return {
        "status": "success",
        "total_threads": len(dumps),
        "threads": dumps
    }


@app.get("/async-stacks")
async def async_stacks_api():
    worker = asyncio.create_task(sample_worker())

    await asyncio.sleep(0.1)

    stacks = await capture_async_stacks()

    await worker

    return {
        "status": "success",
        "total_tasks": len(stacks),
        "tasks": stacks
    }


@app.get("/folded-stacks")
async def folded_stacks_api():
    worker = asyncio.create_task(sample_worker())

    await asyncio.sleep(0.1)

    async_tasks = await capture_async_stacks()

    await worker

    threads = await asyncio.to_thread(capture_thread_dumps)

    result = build_folded_stacks(
        async_tasks,
        threads
    )

    return {
        "status": "success",
        **result
    }



