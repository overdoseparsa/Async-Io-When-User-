import multiprocessing
import time
import os

def worker():
    print(f"PID={os.getpid()}")
    time.sleep(60)

if __name__ == "__main__":
    for _ in range(5):
        multiprocessing.Process(target=worker).start()

    time.sleep(60)
