def convert(number):
    d = ""
    if number % 3 == 0:
        d += "Pling"
    if number % 5 == 0:
        d += "Plang"
    if number % 7 == 0:
        d += "Plong"
    return d or str(number)
