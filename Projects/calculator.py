x = float(input("please, enter a first number: ")) # We can use int() or float(), but we used float() to allow decimal numbers.
y = float(input("please, enter a second number: "))

print(f"{round(x + y, 2):,}") # We used round() to round the result to 2 decimal places.
# We used an f-string to format the string and include the result in the output.
# We used , to separate every three digits for better readability.
# We used 2 as the second argument of round() to round the result to 2 decimal places.
# We can use f"{x + y:,.2f}" to display the result with 2 decimal places and separate every three digits for better readability.


def main():
    a = int(input("please, enter x:"))
    print(" a squared is:", square(a))


def square(n):
    return n ** 2 # We used ** to raise the number to the power of 2. We can also use n * n or pow(n, 2).


main()