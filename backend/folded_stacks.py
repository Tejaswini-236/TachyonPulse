
from collections import Counter


def clean_frame_name(name):
    """Make frame names safe for folded stack format."""
    return str(name or "unknown").replace(";", "_").replace("\n", "_")


def build_folded_stacks(async_tasks, threads):
    """
    Convert async task stacks and OS thread stacks
    into collapsed folded-stack format.
    """

    samples = Counter()

    # Process asynchronous task stacks
    for index, task in enumerate(async_tasks or []):
        task_name = clean_frame_name(
            task.get("task_name", f"Task-{index + 1}")
        )

        frames = task.get("stack", [])

        if not frames:
            continue

        stack_path = [
            "TachyonPulse",
            "Async Tasks",
            task_name
        ]

        stack_path.extend(
            clean_frame_name(frame.get("function"))
            for frame in frames
        )

        samples[";".join(stack_path)] += 1

    # Process operating system thread stacks
    for index, thread in enumerate(threads or []):
        thread_name = clean_frame_name(
            thread.get("thread_name", f"Thread-{index + 1}")
        )

        frames = thread.get("stack_trace", [])

        if not frames:
            continue

        stack_path = [
            "TachyonPulse",
            "OS Threads",
            thread_name
        ]

        stack_path.extend(
            clean_frame_name(frame.get("function"))
            for frame in frames
        )

        samples[";".join(stack_path)] += 1

    folded_stacks = [
        f"{stack} {count}"
        for stack, count in sorted(samples.items())
    ]

    return {
        "format": "collapsed-stack",
        "total_samples": sum(samples.values()),
        "folded_stacks": folded_stacks
    }
