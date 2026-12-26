def square(number):
    if number > 64 or number < 1 :
        raise ValueError("square must be between 1 and 64")
    number = 2 ** (number -1)
    return number

def total():
    n = 1
    total = 0
    for n in range(1 , 65):
        total += square(n)
    return total

