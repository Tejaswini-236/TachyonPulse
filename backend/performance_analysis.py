from backend.metrics_history import get_metrics_history


def calculate_performance_trends():
    history = get_metrics_history()

    if not history:
        return {
            "status": "success",
            "total_records": 0,
            "message": "No historical metrics available",
            "cpu_usage": None,
            "memory_usage": None
        }

    cpu_values = [
        record["cpu_usage_percent"]
        for record in history
    ]

    memory_values = [
        record["memory_usage_percent"]
        for record in history
    ]

    return {
        "status": "success",
        "total_records": len(history),
        "cpu_usage": {
            "average": round(sum(cpu_values) / len(cpu_values), 2),
            "minimum": round(min(cpu_values), 2),
            "maximum": round(max(cpu_values), 2)
        },
        "memory_usage": {
            "average": round(sum(memory_values) / len(memory_values), 2),
            "minimum": round(min(memory_values), 2),
            "maximum": round(max(memory_values), 2)
        }
    }