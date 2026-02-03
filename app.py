import os

def add(first_number, second_number):
    return first_number + second_number

def minus(first_number, second_number):
    return first_number - second_number

def multiply(first_number, second_number):
    return first_number * second_number

def divide(first_number, second_number):
    if second_number == 0:
        return "Error: cannot divide by zero"
    return first_number / second_number

first_number = float(os.getenv("first_number", "0"))
second_number = float(os.getenv("second_number", "0"))

print("FIRST_NUMBER:", first_number)
print("SECOND_NUMBER:", second_number)
print("ADD:", add(first_number, second_number))
print("MINUS:", minus(first_number, second_number))
print("MULTIPLY:", multiply(first_number, second_number))
print("DIVIDE:", divide(first_number, second_number))