import threading


from backend.process_monitor import get_running_processes


REFRESH_INTERVAL = 5.0

_lock = threading.Lock()
_stop_event = threading.Event()
_cache_ready = threading.Event()

_cached_processes = []
_cache_thread = None


def _refresh_process_cache():
    global _cached_processes

    while not _stop_event.is_set():
        try:
            processes = get_running_processes()

            with _lock:
                _cached_processes = processes

            _cache_ready.set()

        except Exception as error:
            print(f"Process cache error: {error}")

        _stop_event.wait(REFRESH_INTERVAL)


def start_process_monitoring():
    global _cache_thread

    if _cache_thread and _cache_thread.is_alive():
        return

    _stop_event.clear()
    _cache_ready.clear()

    _cache_thread = threading.Thread(
        target=_refresh_process_cache,
        name="TachyonPulseProcessMonitor",
        daemon=True
    )

    _cache_thread.start()
    _cache_ready.wait(timeout=3.0)


def stop_process_monitoring():
    _stop_event.set()

    if _cache_thread and _cache_thread.is_alive():
        _cache_thread.join(timeout=3.0)


def get_cached_processes():
    with _lock:
        return list(_cached_processes)
