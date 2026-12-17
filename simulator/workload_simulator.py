
import time
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend"))

from async_stack import capture_async_stacks


def cpu_workload(duration=3):
    print("Starting CPU workload...")

    start_time = time.time()
    count = 0

    while time.time() - start_time < duration:
        count += 1

    print("CPU workload completed!")
    print("Iterations:", count)


def slow_task():
    print("Starting slow task...")

    time.sleep(2)

    print("Slow task completed!")



async def async_worker():
    print("Starting async worker...")
    await asyncio.sleep(2)
    print("Async worker completed!")


async def async_task():
    print("Starting async task...")

    worker = asyncio.create_task(async_worker())

    await asyncio.sleep(0.1)

    stacks = await capture_async_stacks()

    print("\n--- ASYNC STACK REPORT ---")

    for task in stacks:
        print("\nTask:", task["task_name"])

        for frame in task["stack"]:
            print("Function:", frame["function"])

    await worker

    print("Async task completed!")



def memory_workload():
    print("Starting memory workload...")

    data = [0] * 1000000

    print("Memory workload completed!")
    print("Items allocated:", len(data))

    del data


if __name__ == "__main__":

    cpu_workload()

    slow_task()

    asyncio.run(async_task())

    memory_workload()

    print("All workloads completed!")
