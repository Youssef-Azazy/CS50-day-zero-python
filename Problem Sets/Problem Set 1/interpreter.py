expression = input("enter what you want")
[x , y , z]= expression.split()

if y == "+":
    print(float(int(x)+ int(z)))
elif y == "-":
    print(float(int(x)- int(z)))
elif y == "*":
    print(float(int(x)* int(z)))
elif y == "/":
    if int(z) == 0:
        print("enter z != 0")
    else:
        print(float(int(x)/ int(z)))
else:
    print("invalid operator")






