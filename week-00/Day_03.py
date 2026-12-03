score = int(input("please enter your score: "))

if score > 100 or score < 0:
    print("Invalid score. Please enter a score between 0 and 100.")
elif score >= 90: # we can use if 90 <= score <=100 or if score >= 90 and score <= 100
    print("Your grade is A")
elif score >= 80:
    print("Your grade is B")    
elif score >= 70:
    print("Your grade is C")
elif score >= 60:
    print("Your grade is D")
else:
    print("Your grade is F")