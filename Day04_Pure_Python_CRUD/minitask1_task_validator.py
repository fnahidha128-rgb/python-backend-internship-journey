from pydantic import BaseModel, ValidationError

class TaskModel(BaseModel):

    title: str

    priority: str = "low"

    completed: bool = False

task = TaskModel(

    title="Buy Milk"

)

print(task)

print(task.model_dump())

task2 = TaskModel(

    title="Study Python",

    priority="high",

    completed=True

)

print(task2)

try:

    bad_task = TaskModel(

        title=123,

        completed="abc"

    )

except ValidationError as e:

    print("\nValidation Error:")

    print(e)