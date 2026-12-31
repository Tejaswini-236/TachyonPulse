import time
import statistics
import urllib.request
import json

from backend.system_monitor import get_system_metrics
from backend.process_monitor import get_running_processes


def evaluate_direct_monitoring():
    times = []

    print("\nDirect Monitoring Performance")
    print("-----------------------------")

    for run in range(5):
        start = time.perf_counter()

        metrics = get_system_metrics()
        processes = get_running_processes()

        elapsed = time.perf_counter() - start
        times.append(elapsed)

        print(
            f"Run {run + 1}: {elapsed:.4f} seconds | "
            f"Processes: {len(processes)}"
        )

    print("Average:", round(statistics.mean(times), 4), "seconds")
    print("Fastest:", round(min(times), 4), "seconds")
    print("Slowest:", round(max(times), 4), "seconds")


def evaluate_cached_api():
    times = []

    print("\nCached Process API Performance")
    print("------------------------------")

    for run in range(10):
        start = time.perf_counter()

        with urllib.request.urlopen(
            "http://127.0.0.1:8000/processes",
            timeout=5
        ) as response:
            data = json.loads(response.read())

        elapsed = (time.perf_counter() - start) * 1000
        times.append(elapsed)

        print(
            f"Run {run + 1}: {elapsed:.2f} ms | "
            f"Processes: {data['total_processes']}"
        )

    print("Average:", round(statistics.mean(times), 2), "ms")


if __name__ == "__main__":
    evaluate_direct_monitoring()
    evaluate_cached_api()