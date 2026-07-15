import threading

import sys
sys.set_int_max_str_digits(0)

def worker():
    print("start")
    result = sum(i**i for i in range(10000))
    print("done", len(str(result)))

threads = []

for _ in range(5):
    t = threading.Thread(target=worker)
    t.start()
    threads.append(t)

for t in threads:
    t.join()
