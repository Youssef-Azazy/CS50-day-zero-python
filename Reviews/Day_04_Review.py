
def get_name():
    name = input("Please, enter your name: ").strip()
    return name


def calculate_average(a, b, c):
    total = a + b + c
    average = total / 3
    return total, average


def get_grade(average):
    if average >= 90:
        return "Excellent"
    elif average >= 80:
        return "Very Good"
    elif average >= 65:
        return "Good"
    elif average >= 50:
        return "Pass"
    else:
        return "Fail"


def main():
    student_name = get_name()

    a = int(input("Please, enter the first grade: "))
    b = int(input("Please, enter the second grade: "))
    c = int(input("Please, enter the third grade: "))

    if 0 <= a <= 100 and 0 <= b <= 100 and 0 <= c <= 100:
        total, average = calculate_average(a, b, c)
        grade = get_grade(average)

        print("\n----- Student Report -----")
        print("Student Name:", student_name)
        print("Total:", total)
        print("Average:", round(average, 2))
        print("Grade:", grade)

    else:
        print("Please, enter grades between 0 and 100")


if __name__ == "__main__":
    main()

