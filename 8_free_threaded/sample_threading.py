import time
import threading

def cpu_task():
    x = 1
    for i in range(10 ** 7):
        x *= i

def run_in_threads():
    threads = [threading.Thread(target=cpu_task) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

start = time.perf_counter()
run_in_threads()
end = time.perf_counter()
print("Time:", int((end - start) * 1000))