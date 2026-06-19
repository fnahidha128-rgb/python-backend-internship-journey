import json
students=[
    {"id":101, "name":"Arjun", "marks":90},
    {"id":102, "name":"Riya", "marks":85},
    {"id":103, "name":"Vikram", "marks":78},
    {"id":104, "name":"Sneha", "marks":92},
    {"id":105, "name":"Rahul", "marks":88}
]
with open("students.json", "w") as file:
    json.dump(students, file, indent=2)
    print("Data Saved successfully!")
with open("students.json", "r") as file:
    data=json.load(file)
    print("Student Details:")
    for student in data:
        print(f"ID: {student['id']}")
        print(f"Name: {student['name']}")
        print(f"Marks: {student['marks']}\n")
        print()