def main():
    x = int(input("what's x "))
    return "even" if iseven(x) else "odd"

def iseven(n):
    return (n % 2 == 0 )
    # return True if n % 2 == 0 else False

print (main())