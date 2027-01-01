import threading
import psutil
import time

from backend.metrics_history import add_metrics


SAMPLE_INTERVAL = 1.0

_lock = threading.Lock()
_stop_event = threading.Event()
_ready_event = threading.Event()

_monitor_thread = None

_latest_metrics = {
    "cpu_usage_percent": 0.0,
    "total_memory_gb": 0.0,
    "used_memory_gb": 0.0,
    "memory_usage_percent": 0.0
}

_monitoring_status = {
    "is_running": False,
    "is_healthy": False,
    "last_successful_update": None,
    "last_error": None,
    "total_errors": 0
}


def _collect_metrics():
    cpu_usage = psutil.cpu_percent(interval=0.1)
    memory = psutil.virtual_memory()

    metrics = {
        "cpu_usage_percent": cpu_usage,
        "total_memory_gb": round(memory.total / (1024 ** 3), 2),
        "used_memory_gb": round(memory.used / (1024 ** 3), 2),
        "memory_usage_percent": memory.percent
    }

    add_metrics(metrics)


    with _lock:
        _latest_metrics.update(metrics)

        _monitoring_status["is_healthy"] = True
        _monitoring_status["last_successful_update"] = time.time()
        _monitoring_status["last_error"] = None

    _ready_event.set()


def _monitor_loop():
    with _lock:
        _monitoring_status["is_running"] = True

    while not _stop_event.is_set():
        try:
            _collect_metrics()

        except Exception as error:
            with _lock:
                _monitoring_status["is_healthy"] = False
                _monitoring_status["last_error"] = str(error)
                _monitoring_status["total_errors"] += 1

            print(f"Background monitoring error: {error}")

        _stop_event.wait(SAMPLE_INTERVAL)

    with _lock:
        _monitoring_status["is_running"] = False


def start_monitoring():
    global _monitor_thread

    if _monitor_thread and _monitor_thread.is_alive():
        return

    _stop_event.clear()
    _ready_event.clear()

    _monitor_thread = threading.Thread(
        target=_monitor_loop,
        name="TachyonPulseMonitor",
        daemon=True
    )

    _monitor_thread.start()

    _ready_event.wait(timeout=2.0)


def stop_monitoring():
    _stop_event.set()

    if _monitor_thread and _monitor_thread.is_alive():
        _monitor_thread.join(timeout=2.0)


def get_latest_metrics():
    with _lock:
        return _latest_metrics.copy()


def get_monitoring_status():
    with _lock:
        return _monitoring_status.copy()
