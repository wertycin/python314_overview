import time

def cpu_task():
    x = 1
    for i in range(10 ** 7):
        x *= i

start = time.perf_counter()

cpu_task()
cpu_task()
cpu_task()
cpu_task()

end = time.perf_counter()
print("Time:", int((end - start) * 1000))