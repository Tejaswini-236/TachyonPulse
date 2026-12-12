
import time
import asyncio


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


async def async_task():
    print("Starting async task...")

    await asyncio.sleep(2)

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
