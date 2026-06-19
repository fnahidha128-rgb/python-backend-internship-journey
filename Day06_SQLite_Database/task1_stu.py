import sqlite3
conn = sqlite3.connect("students.db")
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT,
               marks INTEGER)''')
students = [
    ("Alice", 60),
    ("Bob", 90),
    ("Charlie", 78),
    ("David", 92),
    ("Eve", 88)
]
for student in students:
    cursor.execute(
       "INSERT INTO students (name, marks) VALUES (?, ?)",
        student)
conn.commit()
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()
for row in rows:
    print(row)
conn.close()