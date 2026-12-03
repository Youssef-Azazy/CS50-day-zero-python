a = int(input("please enter a number: "))
b = int(input("please enter another number: "))
c = int(input("please enter a third number: "))

max_value = a

if b > max_value:
    max_value = b

if c > max_value:
    max_value = c

print(f"The maximum number is {max_value}")

if a > 0 :
    print("a is a positive number")
elif a < 0 :
    print("a is a negative number")
else:
    print("a is a zero number")
if b > 0 :    
    print("b is a positive number")
elif b < 0 :
    print("b is a negative number")
else:
    print("b is a zero number")
if c > 0 :
    print("c is a positive number")
elif c < 0 :
    print("c is a negative number")
else:
    print("c is a zero number")

# Number Analyzer
# This program finds the maximum of three numbers.
# It also determines whether each number is positive, negative, or zero.

# int(): converts user input into integers.
# max_value: stores the largest number found so far.
# if: checks whether a condition is True.
# elif: checks another condition if the previous one is False.
# else: handles the remaining case.
# >: greater than.
# <: less than.
# f-string: formats output using variable values.

# The program performs two tasks:
# 1. Finds the maximum number among three inputs.
# 2. Classifies each number as positive, negative, or zero.