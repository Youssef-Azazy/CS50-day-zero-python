def main():
    while True:
        try:
            x = input("Fraction: ")
            a , b = x.split("/")
            a = int(a)
            b = int(b)
            result = round((a / b) * 100)    

        except ValueError:
            print("please,enter a integer")
            pass
        except ZeroDivisionError:
            print("Division by zero isn't allowed")
            pass
        else:
            if result > 1 and result < 99:  
                print(result,"%" , sep="")
                break
            elif 100 >= result >= 99:
                print("F")
                break
            elif  0 <= result <= 1:
                print("E")
                break
            else:
                pass
            
main()
