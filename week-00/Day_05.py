
def get_numbers():
    a = int(input("please, enter a first number "))
    b = int(input("please, enter a second number "))
    return a , b   
         
def calculate_sum(first , second):
    total = first + second
    return total

def calculate_product(first , second):
    multyplication = first * second
    return multyplication


first , second = get_numbers()
total = calculate_sum(first , second)
multyplication = calculate_product(first , second)
print("total:", total)
print("multyplication:", multyplication)

