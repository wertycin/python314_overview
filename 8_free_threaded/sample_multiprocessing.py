import time
import multiprocessing

def cpu_task():
    x = 1
    for i in range(10 ** 7):
        x *= i

def run_in_processes():
    processes = [multiprocessing.Process(target=cpu_task) for _ in range(4)]
    for p in processes:
        p.start()
    for p in processes:
        p.join()

if __name__ == '__main__':
    start = time.perf_counter()
    run_in_processes()
    end = time.perf_counter()
    print("Time:", int((end - start) * 1000))