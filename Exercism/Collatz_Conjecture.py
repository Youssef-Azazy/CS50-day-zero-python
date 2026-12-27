def steps(number):
    step = 0
    if number < 1:
        raise ValueError("Only positive integers are allowed")  
    while True :
        if number % 2 == 0 :
            number = number //2
            step += 1  
        elif number == 1:
            return(step)
        else:
            number = (number * 3) + 1
            step +=1
