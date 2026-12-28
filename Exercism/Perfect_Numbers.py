def classify(number):
    if number < 1:
        raise ValueError("Classification is only possible for positive integers.")

    d = []

    for i in range(1, number // 2 + 1):
        if number % i == 0:
            d.append(i)

    b = sum(d)

    if b == number:
        return "perfect"
    elif b > number:
        return "abundant"
    else:
        return "deficient"