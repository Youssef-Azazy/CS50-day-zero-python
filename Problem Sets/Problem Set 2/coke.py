Amount_Due =50
while Amount_Due > 0:
    print("Amount Due:" , Amount_Due)
    Insert_cion = int(input("Insert coin: "))
    if Insert_cion == 5 or Insert_cion == 10 or Insert_cion == 25:
        Amount_Due = Amount_Due - Insert_cion

    else:
        print("please:enter a right insert coin")

print("Change Owed:" , Amount_Due*-1)


