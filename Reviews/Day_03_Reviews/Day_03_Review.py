name = " ".join((input("enter your name ").strip().lower().title().replace("," , "").split()))
a = float(input("enter a first degree "))
b = float(input("enter a second degree "))
c = float(input("enter a third degree "))
print("name_student:" , end=" ")
print(name)

def calculate_avr(a ,b ,c ):
    total = a + b + c
    avr = total / 3
    print("sum:", total )
    print("avr:" , avr)
    return avr

def degree(avr):

    if  avr <= 100 and avr >= 0 and 100 >= a >=0 and 0 <= b <= 100 and 100>= c >=0:
        if avr >= 90 :
            print ("gpa is 4:00")
        elif avr >= 80:
            print ("gpa is 3:00")
        elif avr >= 70:
            print ("gpa is 2:00")
        elif avr >= 60:
            print ("gpa is 1:00")  
        else:
            print("faild")
    else: 
        print("invalid degree, enter positive number between 0 and 100")


result = calculate_avr(a ,b ,c)

degree(result)
