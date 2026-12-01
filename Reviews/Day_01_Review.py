# input: is a unit that is demond of user to write
# print: is a unit that is show words I need to write
# veriable: is a unit that is used to store data 
# sep: is unit that is used to separate the words in (print())
# end: is unit that is used to end the words in (print())
# The deference between (+) and (,) is that (+) is used to join words together 
# (,) is used to separate the words in (print())
# (#) is used to write comments in the code

name = input("What is your name? ")
age = input("What is your age? ")
university = input("What is your university? ")
major = input("What is your major? ")
#This is a program is used to greet the user in Course_CS50
print("welcome to CS50 ")
print("Name: ", name, sep="")
print("Age: ", age, sep="")
print("University: ", university, sep="")
print("Major: ", major, end="\n")

# everything is returned as a string
# Will be printed Hello-World
# Will be printed Hello World
# Will be printed HelloWorld
# Yes
# I haven't studied that yet
