from utils import greet, calculate_grade

name = input("Enter your name: ")
marks = float(input("Enter your marks: "))




print(greet(name))

grade = calculate_grade(marks)

print(f"Grade: {grade}")