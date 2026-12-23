def main(sides):
    sides = [float(side) for side in sides]
    a , b , c = sides
    if is_valid(sides):
        return equilateral(sides) , isosceles(sides) , scalene(sides)
    return False
def is_valid(sides):
    a ,b ,c = sides
    return (
        a > 0 and b > 0 and c > 0
        and a + b > c
        and a + c > b
        and b + c > a
    )
def equilateral(sides):
    a , b , c = sides
    if is_valid(sides):
        return a == b == c
    return False
def isosceles(sides):
    a, b, c = sides
    if is_valid(sides):
            return a == b  or b == c  or c == a  
    return False
def scalene(sides):
    if is_valid(sides):
        if equilateral(sides) == False and isosceles(sides) == False:
            return True
    return False