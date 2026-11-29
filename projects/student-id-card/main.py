# Week 1 project: Student ID Card
# Uses only variables, f-strings and string methods (input() is not in the course yet).
# Change the values in the "Data" section to make your own card.

# ===== Data =====
name = "youssef azazy"
university = "Menofia University"
major = "Computer and Electrical Engineering"
study_years = 5          # length of the program
current_year = 1         # which year I am in now
start_year = 2026        # the year I started engineering

# ===== Calculations =====
graduation_year = start_year + study_years
years_left = study_years - current_year

# ===== Layout =====
width = 50
line = "=" * width

print(line)
print("STUDENT ID CARD".center(width))
print(line)
print(f"Name       : {name.title()}")
print(f"University : {university}")
print(f"Major      : {major}")
print(f"Year       : {current_year} of {study_years}")
print(f"Graduation : {graduation_year}")
print(f"Years left : {years_left}")
print(line)
