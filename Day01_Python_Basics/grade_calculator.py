total=0
for i in range(1,6):
    mark=float(input(f"Enter the mark of subject {i}: "))
    total += mark
average=total/5
if average >= 90:
    grade='A'
elif average >= 80:
    grade='B'
elif average >= 70:
    grade='C'
elif average >= 60:
    grade='D'
else:
    grade='F'
print("\nAverage Marks:", round(average, 2))
print("Grade:",grade)