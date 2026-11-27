try:
    n = int(input("n = "))
    divide = 100 / n
    print("Division is: ",divide)
except ValueError:
    print("Enter a Valid Number!")
except ZeroDivisionError:
    print("You Can't Divide by Zero")
#Try All Possible Outputs