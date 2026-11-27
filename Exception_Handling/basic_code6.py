#raise Exception
try:
    age = 15
    if age < 18:
        raise ValueError("Age should be greater than 18")
    print("Eligible")
except ValueError as e:
    print("Error:", e)
else:
    print("Access Granted")