
import sys
import threading
import traceback
import time


def worker_task(name):
    print(f"{name} started...")

    time.sleep(5)

    print(f"{name} completed!")


def capture_thread_dumps():
    print("\n===== OS THREAD DUMP =====")

    frames = sys._current_frames()

    for thread in threading.enumerate():

        print("\n---------------------------")
        print("Thread Name:", thread.name)
        print("Thread ID:", thread.ident)
        print("Thread Status:", thread.is_alive())

        frame = frames.get(thread.ident)

        if frame:
            print("\nStack Trace:")
            traceback.print_stack(frame)


if __name__ == "__main__":

    thread1 = threading.Thread(
        target=worker_task,
        args=("Worker-1",)
    )

    thread2 = threading.Thread(
        target=worker_task,
        args=("Worker-2",)
    )

    thread1.start()
    thread2.start()

    time.sleep(1)

    capture_thread_dumps()

    thread1.join()
    thread2.join()

    print("\nAll threads completed!")
