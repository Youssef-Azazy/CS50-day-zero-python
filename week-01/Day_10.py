def main():
    number = get_number()
    moew(number)

def get_number():
    while True:
        n = int(input("what's the number?"))
        if n > 0:
            break
    return n    

def moew(n):
    for _ in range(n):
        print("moew")
main()