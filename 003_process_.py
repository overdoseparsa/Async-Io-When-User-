from multiprocessing import Process
import sys

sys.set_int_max_str_digits(0)


def worker():
    print("start")
    result = sum(i**i for i in range(10000))
    print("done", len(str(result)))


if __name__ == "__main__":
    processes = []

    for _ in range(5):
        p = Process(target=worker)
        p.start()
        processes.append(p)

    for p in processes:
        p.join()
