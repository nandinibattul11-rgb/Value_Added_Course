import threading
def greet(name):
    print("Hello",name)
    
t1 = threading.Thread(target=greet,args=(,"Nandini"))
t1.start()
t1.join()

def greet(name,age):
    print()