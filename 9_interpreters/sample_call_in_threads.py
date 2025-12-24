import time
from concurrent import interpreters

def cpu_task():
    x = 1
    for i in range(10 ** 7):
        x *= i

def run_in_interpreters():
    inters = [interpreters.create() for _ in range(4)]
    funcs = [inter.call_in_thread(cpu_task) for inter in inters]
    for f in funcs:
        f.join()

start = time.perf_counter()
run_in_interpreters()
end = time.perf_counter()
print("Time:", int((end - start) * 1000))