from pydantic import BaseModel, ValidationError


# -------------------- Custom Exceptions --------------------

class TaskNotFoundError(Exception):
    pass


# -------------------- Pydantic Model --------------------

class Task(BaseModel):
    title: str
    completed: bool = False


# -------------------- In-Memory Storage --------------------

tasks: dict[int, dict] = {}

current_id = 1


# -------------------- CRUD Functions --------------------

def get_all_tasks() -> list[dict]:
    return list(tasks.values())


def get_task(id: int) -> dict:
    if id not in tasks:
        raise TaskNotFoundError("Task not found.")

    return tasks[id]


def create_task(data: dict) -> dict:
    global current_id

    task = Task(**data)

    new_task = {
        "id": current_id,
        "title": task.title,
        "completed": task.completed
    }

    tasks[current_id] = new_task

    current_id += 1

    return new_task


def update_task(id: int, data: dict) -> dict:
    if id not in tasks:
        raise TaskNotFoundError("Task not found.")

    task = Task(**data)

    tasks[id]["title"] = task.title
    tasks[id]["completed"] = task.completed

    return tasks[id]


def delete_task(id: int) -> bool:
    if id not in tasks:
        raise TaskNotFoundError("Task not found.")

    del tasks[id]

    return True


# -------------------- CLI Menu --------------------

while True:
    print("\n===== Task Manager =====")
    print("1. Create Task")
    print("2. View All Tasks")
    print("3. View Task By ID")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Exit")

    choice = input("Enter choice: ")

    try:

        if choice == "1":

            title = input("Enter task title: ")

            task = create_task(
                {
                    "title": title
                }
            )

            print("Created:", task)

        elif choice == "2":

            print(get_all_tasks())

        elif choice == "3":

            task_id = int(input("Enter task id: "))

            print(get_task(task_id))

        elif choice == "4":

            task_id = int(input("Enter task id: "))

            title = input("Enter new title: ")

            completed = input(
                "Completed? (true/false): "
            ).lower() == "true"

            updated = update_task(
                task_id,
                {
                    "title": title,
                    "completed": completed
                }
            )

            print("Updated:", updated)

        elif choice == "5":

            task_id = int(input("Enter task id: "))

            delete_task(task_id)

            print("Task deleted.")

        elif choice == "6":

            print("Goodbye!")
            break

        else:

            print("Invalid choice.")

    except TaskNotFoundError as e:

        print("Error:", e)

    except ValidationError as e:

        print("Validation Error:")
        print(e)

    except ValueError:

        print("Please enter a valid number.")