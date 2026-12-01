"""Student info card.

Asks the user a few questions and prints the answers as a formatted card.

Week 0 concepts: input(), print(), variables, sep, end, string concatenation.

Notes: equivalent ways to print a greeting
    print("hello,", name)                   # sep=" " is the default
    print("hello, " + name + "!")           # "+" joins strings, no automatic space
    print("hello,", name, sep=" ", end="!\n")
"""

# input() always returns a string, even if the user types a number.
first_name = input("What is your first name? ")
last_name = input("What is your last name? ")
age = input("How old are you? ")
country = input("Where are you from? ")
favorite_language = input("What is your favorite programming language? ")
university = input("Which university do you attend? ")
major = input("What are you majoring in? ")
year = input("What year are you in? ")

print("========== Student Info ==========")
print("Name:", first_name, last_name)
print("Age:", age)
print("Country:", country)
print("Favorite programming language:", favorite_language)
print("University:", university)
print("Major:", major)
print("Year:", year)
print("==================================")
