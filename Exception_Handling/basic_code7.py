class InvalidAge(Exception):
    pass

try:
    age = int(input("Age = "))
    if age < 18:
        raise InvalidAge("Age Should be Greater than 18")
    print("Eligible")
# except InvalidAge as e:
#     print("Error:", e)
finally:
    print("Access Granted")