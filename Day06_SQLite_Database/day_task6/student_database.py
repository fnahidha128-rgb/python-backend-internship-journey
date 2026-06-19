import sqlite3


# ---------------- CREATE TABLE ----------------

def create_table():
    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            marks INTEGER NOT NULL
        )
        """
    )

    conn.commit()
    conn.close()


# ---------------- INSERT ----------------

def insert_student(name, marks):
    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, marks) VALUES (?, ?)",
        (name, marks)
    )

    conn.commit()
    conn.close()


# ---------------- GET ALL ----------------

def get_all_students():
    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    return students


# ---------------- GET BY ID ----------------

def get_student_by_id(id):
    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (id,)
    )

    student = cursor.fetchone()

    conn.close()

    return student


# ---------------- UPDATE ----------------

def update_marks(id, new_marks):
    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute(
        "UPDATE students SET marks = ? WHERE id = ?",
        (new_marks, id)
    )

    conn.commit()
    conn.close()


# ---------------- DELETE ----------------

def delete_student(id):
    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()


# ---------------- ABOVE THRESHOLD ----------------

def get_students_above(threshold):
    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE marks > ?",
        (threshold,)
    )

    students = cursor.fetchall()

    conn.close()

    return students


# ---------------- MAIN MENU ----------------

create_table()

while True:

    print("\n===== STUDENT DATABASE SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Find Student By ID")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Students Above Threshold")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        name = input("Enter name: ")

        marks = int(input("Enter marks: "))

        insert_student(name, marks)

        print("Student added.")

    elif choice == "2":

        students = get_all_students()

        for student in students:
            print(student)

    elif choice == "3":

        student_id = int(input("Enter ID: "))

        student = get_student_by_id(student_id)

        print(student)

    elif choice == "4":

        student_id = int(input("Enter ID: "))

        marks = int(input("Enter new marks: "))

        update_marks(student_id, marks)

        print("Marks updated.")

    elif choice == "5":

        student_id = int(input("Enter ID: "))

        delete_student(student_id)

        print("Student deleted.")

    elif choice == "6":

        threshold = int(input("Enter threshold: "))

        students = get_students_above(threshold)

        for student in students:
            print(student)

    elif choice == "7":

        print("Goodbye!")

        break

    else:

        print("Invalid choice.")