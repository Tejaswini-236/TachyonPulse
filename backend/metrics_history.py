from collections import deque
import threading
import time


MAX_HISTORY = 300

_history = deque(maxlen=MAX_HISTORY)
_lock = threading.Lock()


def add_metrics(metrics):
    record = {
        "timestamp": time.time(),
        "cpu_usage_percent": metrics["cpu_usage_percent"],
        "total_memory_gb": metrics["total_memory_gb"],
        "used_memory_gb": metrics["used_memory_gb"],
        "memory_usage_percent": metrics["memory_usage_percent"]
    }

    with _lock:
        _history.append(record)


def get_metrics_history():
    with _lock:
        return list(_history)


def clear_metrics_history():
    with _lock:
        _history.clear()