import time
import os


print('App pid:', os.getpid())

cnt = 0


def task1():
    global cnt
    for _ in range(100):
        time.sleep(5)
        print('sleeping')
        cnt += 1

def task2():
    print('Важная функция')
    task1()


def task3():
    print('Очень важная функция')

def main():
    task2()
    task3()

if __name__ == '__main__':
    main()
