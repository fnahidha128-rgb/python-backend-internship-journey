import sqlite3


def get_connection():

    conn = sqlite3.connect("app.db")

    conn.row_factory = sqlite3.Row

    return conn


def init_db():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            status TEXT NOT NULL
        )
        """
    )

    conn.commit()

    conn.close()


# GET ALL TASKS
def db_get_all_tasks():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks"
    )

    rows = cursor.fetchall()

    conn.close()

    return [dict(row) for row in rows]


# SEARCH BY STATUS
def db_get_tasks_by_status(status):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE status = ?",
        (status,)
    )

    rows = cursor.fetchall()

    conn.close()

    return [dict(row) for row in rows]


# GET ONE TASK
def db_get_task(task_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    )

    row = cursor.fetchone()

    conn.close()

    if row:

        return dict(row)

    return None


# CREATE TASK
def db_create_task(data):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO tasks(title, status)
        VALUES(?, ?)
        """,
        (
            data.title,
            "pending"
        )
    )

    conn.commit()

    new_id = cursor.lastrowid

    conn.close()

    return db_get_task(new_id)


# UPDATE TASK
def db_update_task(task_id, data):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE tasks
        SET title = ?, status = ?
        WHERE id = ?
        """,
        (
            data.title,
            data.status,
            task_id
        )
    )

    conn.commit()

    conn.close()

    return db_get_task(task_id)


# DELETE TASK
def db_delete_task(task_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM tasks
        WHERE id = ?
        """,
        (task_id,)
    )

    conn.commit()

    deleted_rows = cursor.rowcount

    conn.close()

    return deleted_rows > 0