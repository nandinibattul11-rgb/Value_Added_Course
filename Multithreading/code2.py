#Thread() creates a thread Object
import threading
#By Default Also Thread Is Running It means 4 threads Are Running
def greet():
    print("Hello from the Thread")
    
def welcome():
    print("Welcome Thread")
    
def sample():
    print("Thred is Running.....")
    
t1 = threading.Thread(target=greet)
t2 = threading.Thread(target=welcome)
t3 = threading.Thread(target=sample)

t1.start()
t2.start()
t3.start()
    