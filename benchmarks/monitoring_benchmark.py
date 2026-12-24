import time
from backend.system_monitor import get_system_metrics
from backend.process_monitor import get_running_processes


def run_monitoring_benchmark():

    start_time = time.perf_counter()

    metrics = get_system_metrics()
    processes = get_running_processes()

    elapsed_time = time.perf_counter() - start_time

    results = {
        "cpu_usage_percent": metrics["cpu_usage_percent"],
        "memory_usage_percent": metrics["memory_usage_percent"],
        "total_processes": len(processes),
        "monitoring_time_seconds": round(elapsed_time, 4)
    }

    print("\nTachyonPulse Monitoring Benchmark")
    print("---------------------------------")

    for key, value in results.items():
        print(f"{key}: {value}")

    return results


if __name__ == "__main__":
    run_monitoring_benchmark()
