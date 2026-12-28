
def classify(number):
    numbers = list(range(1 , number//2 + 1 ))
    b = list(range(2 ,number // 2 + 2, 2))
    if sum(numbers) == number:
        return "perfect"
    elif sum(b) == number:
        return "abundant"
    else:
        return "deficient"


number = int(input())
print(classify(number))