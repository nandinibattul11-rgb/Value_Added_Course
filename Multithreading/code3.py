import threading
import time
def greet():
    print("Hello from the Thread")
    print("Start")
    time.sleep(3)
    print("After Waiting")
    
t1 = threading.Thread(target=greet)
t1.start()
t1.join()
print("Main Program Ended")
