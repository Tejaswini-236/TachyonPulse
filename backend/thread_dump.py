
import sys
import threading
import time
import traceback


def worker_task(name):
    print(f"{name} started...")
    time.sleep(5)
    print(f"{name} completed!")


def capture_thread_dumps():
    """Capture all active OS threads as structured data."""

    frames = sys._current_frames()
    results = []

    for thread in threading.enumerate():

        frame = frames.get(thread.ident)

        stack_trace = []

        if frame:
            extracted = traceback.extract_stack(frame)

            stack_trace = [
                {
                    "function": item.name,
                    "file": item.filename,
                    "line": item.lineno
                }
                for item in extracted
            ]

        results.append({
            "thread_name": thread.name,
            "thread_id": thread.ident,
            "is_alive": thread.is_alive(),
            "stack_trace": stack_trace
        })

    return results


if __name__ == "__main__":

    thread1 = threading.Thread(
        target=worker_task,
        args=("Worker-1",),
        name="Worker-1"
    )

    thread2 = threading.Thread(
        target=worker_task,
        args=("Worker-2",),
        name="Worker-2"
    )

    thread1.start()
    thread2.start()

    time.sleep(1)

    print("\n===== OS THREAD DUMP =====")

    dumps = capture_thread_dumps()

    for thread in dumps:
        print("\nThread Name:", thread["thread_name"])
        print("Thread ID:", thread["thread_id"])
        print("Thread Status:", thread["is_alive"])

        for frame in thread["stack_trace"]:
            print(
                "Function:", frame["function"],
                "| Line:", frame["line"]
            )

    thread1.join()
    thread2.join()

    print("\nAll threads completed!")

