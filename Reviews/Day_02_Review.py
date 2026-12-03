def calculate (first_num, second_num):
    return first_num + second_num, first_num - second_num, first_num * second_num, first_num / second_num

name = input("what is your name? " ) 


age = int(input("what is your age? ")) 

weight = float(input("what is your weight? "))

first_num ,second_num =  float(input("\nEnter first number: " )), float(input("Enter second number: " ))

print("-- User Information --")
print(f"Hello, {name}! \nYou are {age} years old.\nYour weight is {weight:.2f} kg." , sep=" ")

print("\n-- Calculator --")
result = calculate(first_num, second_num)
print(f"Addition, {result[0]}\nSubtraction, {result[1]}\nMultiplication:{result[2]}\nDivision, {round(result[3], 2)}.".replace(",", ":") , end="\n")

print(f"After 5 years, you will be {age + 5} years old.")

print(" ".join(name.split()))