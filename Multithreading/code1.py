#Tasks Excecuted One After Another
#The Next Starts after Previous Finishes
import time
def t1():
    print("Task1 Started")
    time.sleep(2)
    print("Task1 Completed")
    
def t2():
    print("Task2 Started")
    time.sleep(2)
    print("Task2 Completed")
    
t1()
t2()