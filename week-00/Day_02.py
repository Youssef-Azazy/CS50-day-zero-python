def main():
    name = input("Enter your name: ").strip().title()

    # We used def main() to define the main function that will run the code inside it.
    # Here we used strip() to remove spaces from the beginning and the end.
    # We used title() to capitalize the first letter of each word in the name.
    # We didn't use capitalize() because it only capitalizes the first letter of the entire string.

    first, last = name.split(" ")
    # We used split(" ") to split the name into a list of words separated by spaces.

    hello()
    hello(first)
    # We used hello() to call the hello function and run the code inside it.


def hello(to="world"):
    print(f"hello, \"{to}\"")
    # We used an f-string to include the first name in the greeting.
    # We can escape special characters in a string by using a backslash (\) before the character.


main()

# We used main() to call the main function and run the code inside it.