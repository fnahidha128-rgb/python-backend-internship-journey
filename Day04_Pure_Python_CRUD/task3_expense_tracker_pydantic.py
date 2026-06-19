from pydantic import BaseModel, ValidationError
import json
class Expense(BaseModel):

    category: str

    amount: float
try:
    expense = Expense(
        category="Food",
        amount= 250.0
    )
    print(expense)
    expense_dict = expense.model_dump()
    with open("expenses.json", "w") as file:
        json.dump(expense_dict, file, indent=2)
        print("✅ Expense added successfully")
except ValidationError as e:
    print(e)