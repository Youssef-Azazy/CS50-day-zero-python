age = int(input("please enter your age: "))
valid_id = input("do you have a valid ID? (True/False/Yes/No): ").lower() in ["true", "yes"]
passed_test = input("have you passed the test? (True/False/Yes/No): ").lower() in ["true", "yes"]
approval = input("have you been approved? (True/False/Yes/No): ").lower() in ["true", "yes"]

if age>= 18:
    if valid_id and passed_test and approval:
        print("eligible")
    elif not valid_id  or not passed_test  or not approval :
        print("not eligible")
    else:
        print("not eligible") 
else:            
    print("not eligible")  
    

# Eligibility Checker
# This program checks whether a person is eligible based on four conditions.

# input(): gets information from the user.
# int(): converts the age input into an integer.
# lower(): converts the user's answer to lowercase.
# in: checks whether the user's answer exists in the list ["true", "yes"].
# The comparison returns a Boolean value (True or False).

# if: checks whether the person's age is 18 or older.
# and: checks whether all three requirements are satisfied.
# elif: checks whether at least one requirement is not satisfied.
# not: reverses a Boolean value.
# or: checks whether at least one condition is True.
# else: handles cases where previous conditions are not satisfied.

# The person is eligible only if:
# 1. Their age is 18 or older.
# 2. They have a valid ID.
# 3. They have passed the test.
# 4. They have received approval.