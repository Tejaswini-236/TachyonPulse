import threading
import psutil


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


def _collect_metrics():
    cpu_usage = psutil.cpu_percent(interval=0.1)
    memory = psutil.virtual_memory()

    metrics = {
        "cpu_usage_percent": cpu_usage,
        "total_memory_gb": round(memory.total / (1024 ** 3), 2),
        "used_memory_gb": round(memory.used / (1024 ** 3), 2),
        "memory_usage_percent": memory.percent
    }

    with _lock:
        _latest_metrics.update(metrics)

    _ready_event.set()


def _monitor_loop():
    while not _stop_event.is_set():
        try:
            _collect_metrics()
        except Exception as error:
            print(f"Background monitoring error: {error}")

        _stop_event.wait(SAMPLE_INTERVAL)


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

    # Wait for the first metrics sample during application startup.
    _ready_event.wait(timeout=2.0)


def stop_monitoring():
    _stop_event.set()

    if _monitor_thread and _monitor_thread.is_alive():
        _monitor_thread.join(timeout=2.0)


def get_latest_metrics():
    with _lock:
        return _latest_metrics.copy()
