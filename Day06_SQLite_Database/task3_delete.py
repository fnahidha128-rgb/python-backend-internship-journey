import sqlite3
conn = sqlite3.connect("students.db")
cursor = conn.cursor()
name = "Alice"
cursor.execute(
    "DELETE FROM students WHERE name = ?", (name,)
)
conn.commit()
cursor.execute("SELECT * FROM students")
students = cursor.fetchall()
for student in students:
    print(student)
conn.close()