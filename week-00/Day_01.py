

#this is program that will greet you with your name
#print("hello, ", end="")
#we can write print("hello, ", end="") instead of end=""
#print(name, end="!\n")

#we can write print(" !") instead of end=" !"
#print("hello,", name, "!")
#we can also write print("hello, " + name + "!") with space after the comma
#instead of all of that we can write print("hello,", name, sep=" ", end="!")

first_name = input("What is your first name? ")
last_name = input("What is your last name? ")
age = input("How old are you? ")
country = input("Where are you from? ")
favorite_language_programming = input("What is your favorite programming language? ")
university = input("What's your institution? ")
major = input("Whatacha majoring in? ")
grade = input("What grade are you in? ")

print("==========student info==========")
print("Name:", first_name+ " " + last_name,sep=" ", end="\n")
print("Age:", age)
print("Country:", country, end="\n")
print("Favorite Programming Language:", favorite_language_programming,sep=" ", end="\n")
print("Institution:", university, end="\n")
print("Major:", major, end="\n")
print("Grade:", grade, end="\n")
print("================================")