print("Division Program")
print("Using Try And Except")
try: #Risky Code
    n = int(input("n = "))
    divide = 100 / n
    print("Division is: ",divide)
except ValueError:
    print("Enter a Valid Number!")
except ZeroDivisionError:
    print("You Can't Divide by Zero")
else:
    print("Program Exceuted Successfully!")
finally: #Whatever We run it will execute compulsory
    print("This is Mandatory Block")