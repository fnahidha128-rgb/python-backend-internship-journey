def calculate_grade(marks: int) -> str:
    if marks >= 90:
        return 'A'
    elif marks >= 80:
        return 'B'
    elif marks >= 70:
        return 'C'
    elif marks >= 60:
        return 'D'
    else:
        return 'F'
marks = int(input("Enter the marks: "))
grade = calculate_grade(marks)
print(f"Grade: {grade}")
