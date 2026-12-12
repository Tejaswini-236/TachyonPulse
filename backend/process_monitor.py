
import psutil


def get_running_processes():
    processes = []

    for process in psutil.process_iter(
        ['pid', 'name', 'memory_info']
    ):
        try:
            info = process.info

            processes.append({
                "pid": info["pid"],
                "name": info["name"],
                "memory_mb": round(
                    info["memory_info"].rss / (1024 * 1024), 2
                )
            })

        except (psutil.NoSuchProcess,
                psutil.AccessDenied):
            continue

    return processes


if __name__ == "__main__":
    for process in get_running_processes():
        print(process)
