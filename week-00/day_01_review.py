"""Day 1 review: print(), input(), variables, sep, end and comments.

Key terms
- input(): reads a line of text typed by the user.
- print(): displays text on the screen.
- variable: a name that stores a value.
- sep: the separator print() puts between its arguments (default: a space).
- end: what print() adds at the end of its output (default: a newline).
- "+" vs ",": "+" joins strings with no space between them;
  "," separates the arguments of print() and adds a space.
- "#": starts a comment, and Python ignores the rest of the line.
- input() always returns a string, even if the user types a number.
"""

# Greet the user, then collect and show a short profile.
print("Welcome to CS50!")

name = input("What is your name? ")
age = input("What is your age? ")
university = input("What is your university? ")
major = input("What is your major? ")

print("Name:", name)
print("Age:", age)
print("University:", university)
print("Major:", major)
