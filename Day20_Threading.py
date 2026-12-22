import threading
import time
def fun1():
    for i in range(1,11,1):
        print(i)
        time.sleep(2)
def fun2():
    for i in range(1,11,1):
        print("*")
        time.sleep(1)
thread1 = threading.Thread(target=fun1)
thread2 = threading.Thread(target=fun2)
thread1.start()
thread2.start()
thread1.join()
thread2.join()
