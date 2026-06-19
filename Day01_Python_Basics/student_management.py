class Student:
    def __init__(self,student_id,name,marks):
        self.student_id=student_id
        self.name=name
        self.marks=marks

    def calculate_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 80:
            return "B"
        elif self.marks >= 70:
            return "C"
        elif self.marks >= 60:
            return "D"
        else:
            return "F"
    def display(self):
        print("Student ID:",self.student_id)
        print("Name:",self.name)
        print("Marks:",self.marks)
        print("Grade:", self.calculate_grade())
        print()
        
student1=Student(101,'Arjun',90)
student2=Student(102,'Jyon',80)
student3=Student(103,'Sham',85)
students=[ student1, student2, student3]
for student in students:
    student.display()
