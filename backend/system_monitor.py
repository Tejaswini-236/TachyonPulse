
import psutil


def get_system_metrics():

    cpu_usage = psutil.cpu_percent(interval=0.1)

    memory = psutil.virtual_memory()

    return {
        "cpu_usage_percent": cpu_usage,
        "total_memory_gb": round(memory.total / (1024 ** 3), 2),
        "used_memory_gb": round(memory.used / (1024 ** 3), 2),
        "memory_usage_percent": memory.percent
    }
