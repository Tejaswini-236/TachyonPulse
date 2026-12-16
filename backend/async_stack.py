
import asyncio


def get_coroutine_stack(coro):
    """Reconstruct the coroutine await stack."""

    stack = []
    visited = set()

    current = coro

    while current is not None and id(current) not in visited:
        visited.add(id(current))

        frame = getattr(current, "cr_frame", None)

        if frame is None:
            frame = getattr(current, "gi_frame", None)

        if frame is not None:
            stack.append({
                "function": frame.f_code.co_name,
                "file": frame.f_code.co_filename,
                "line": frame.f_lineno
            })

        current = (
            getattr(current, "cr_await", None)
            or getattr(current, "gi_yieldfrom", None)
        )

    return stack


async def capture_async_stacks():
    """Capture all active asyncio task stacks."""

    tasks = asyncio.all_tasks()
    results = []

    for task in tasks:
        coro = task.get_coro()

        results.append({
            "task_name": task.get_name(),
            "status": "done" if task.done() else "running",
            "stack": get_coroutine_stack(coro)
        })

    return results



async def sample_worker():
    print("Worker started...")
    await asyncio.sleep(2)
    print("Worker completed!")


async def main():
    worker = asyncio.create_task(sample_worker())

    await asyncio.sleep(0.1)

    stacks = await capture_async_stacks()

    for task in stacks:
        print("\nTask:", task["task_name"])
        print("Status:", task["status"])

        for frame in task["stack"]:
            print(
                "Function:", frame["function"],
                "| Line:", frame["line"]
            )

    await worker


if __name__ == "__main__":
    asyncio.run(main())

