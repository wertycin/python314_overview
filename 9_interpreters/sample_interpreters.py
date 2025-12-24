import time
from concurrent import interpreters
import threading

def cpu_task():
    x = 1
    for i in range(10 ** 7):
        x *= i

def get_task(inter, func_to_exec):
    def task():
        inter.call(func_to_exec)
    return task

def run_in_interpreters():
    inters = [interpreters.create() for _ in range(4)]
    tasks = [get_task(inter, cpu_task) for inter in inters]
    threads = [threading.Thread(target=task) for task in tasks]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

start = time.perf_counter()
run_in_interpreters()
end = time.perf_counter()
print("Time:", int((end - start) * 1000))