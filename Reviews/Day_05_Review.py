def student_information():
    name_student = input("please, enter your name ").strip()
    first_subject = input("please, enter a first subject name ").strip()

    second_subject = input("please, enter a second subject name ").strip() 

    third_subject = input("please, enter a third subject name ").strip()

    return name_student , first_subject  , second_subject ,  third_subject



def degree_imformation():
    first_degree = float(input("please, enter a first subject degree "))   
    second_degree = float(input("please, enter a second subject degree "))    
    third_degree = float(input("please, enter a third subject degree "))
    if first_degree > 100 or first_degree < 0 or second_degree > 100 or second_degree < 0 or third_degree > 100 or third_degree < 0 :
        return
    return first_degree , second_degree , third_degree

def calculate_total(first_degree , second_degree , third_degree ):
    total = first_degree + second_degree + third_degree
    return total

def calculate_average(total):
    average = total / 3
    return average


def get_grade(average):
    if average >= 90 :
        return("Excellent")
    elif average >= 80 :
        return("Very Good")
    elif average >= 70 :
        return("Good")
    elif average >= 60 :
        return("Pass")
    else :
        return("fail")

def get_program_type():
    type_program = input("please: enter a name program(report / grade / details)").lower().strip()
    match type_program:
        case "report":
            return("Student Report")   
        case "grade":
            return("Grade Only")   
        case "details":
            return("Calculation Details")
        case _:
            return("Invalid program type")

def calculate():
    a = float(input("Please, enter a first number: "))
    b = float(input("Please, enter a second number: "))
    separator = input(
        "Enter operation (add / subtract / multy / division): "
    ).lower().strip()

    if separator == "add":
        return f"{a} + {b} =", a + b

    elif separator == "subtract":
        return f"{a} - {b} =", a - b

    elif separator == "multy":
        return f"{a} * {b} =", a * b

    elif separator == "division":
        if b == 0:
            return "Error: Division by zero is not allowed", None
        else:
            return f"{a} / {b} =", a / b

    else:
        return "Error: Invalid operation", None

def main():     
    type_program = get_program_type()
    name_student , first_subject  , second_subject ,  third_subject = student_information()
    degree = degree_imformation()
    if degree is None : 
        print("please, enter numbers between 0 and 100")
        return  
    else:  
        first_degree , second_degree , third_degree = degree 
        total = calculate_total(first_degree , second_degree , third_degree )
        average = calculate_average(total)
        Grade = get_grade(average)

    if type_program == "Student Report" :  

        print(f"___{type_program}__")
        print("Name:" , name_student)
        print("First_subject:" , first_subject)
        print("First_degree:" ,first_degree)
        print("Second_subject:" , second_subject)
        print("Second_degree:" , second_degree)
        print("Third_subject:" , third_subject)
        print("Third_degree:" , third_degree)
        print("Total:" , total)
        print("Average:" , round(average, 2))
        print("Grade:" , Grade)
        operation, result = calculate()
        if result is None:
             print(operation)
        else:
            print(operation, result)

        print("_____________")

    elif type_program == "Grade Only":
        print(f"___{type_program}__")
        print("Total:" , total)
        print("Average:" , round(average, 2))
        print("Grade:" , Grade)
        
        print("_____________")

    elif  type_program == "Calculation Details": 

        print("First_degree:" ,first_degree)
        print("Second_degree:" , second_degree)
        print("Third_degree:" , third_degree)
        print("Total:" , total)
        print("Average:" , round(average, 2))
        print("Grade:" , Grade)        
        operation, result = calculate()

        if result is None:
            print(operation)
        else:
            print(operation, result)
        print("_____________")

    else : 
        print("Invalid program type")
if __name__ == "__main__":
    main()