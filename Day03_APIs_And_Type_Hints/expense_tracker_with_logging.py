import json

from datetime import datetime

from typing import Callable, Any

# Decorator with type hints

def log_call(func: Callable) -> Callable:

    def wrapper(*args: Any, **kwargs: Any) -> Any:

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("log.txt", "a") as file:

            file.write(

                f"{timestamp} | "

                f"{func.__name__} | "

                f"args={args} | "

                f"kwargs={kwargs}\n"

            )

        return func(*args, **kwargs)

    return wrapper

# Add Expense

@log_call

def add_expense(category: str, amount: float) -> None:

    try:

        with open("expenses.json", "r") as file:

            expenses: list[dict] = json.load(file)

    except:

        expenses = []

    expense: dict = {

        "category": category,

        "amount": amount

    }

    expenses.append(expense)

    with open("expenses.json", "w") as file:

        json.dump(expenses, file, indent=2)

    print("✅ Expense added successfully!")

# View All Expenses

@log_call

def view_all() -> None:

    try:

        with open("expenses.json", "r") as file:

            expenses: list[dict] = json.load(file)

    except:

        expenses = []

    if not expenses:

        print("No expenses found.")

        return

    print("\n===== ALL EXPENSES =====")

    for i, expense in enumerate(expenses, start=1):

        print(

            f"{i}. {expense['category']} - ₹{expense['amount']}"

        )

# Expense Summary

@log_call

def get_summary() -> None:

    try:

        with open("expenses.json", "r") as file:

            expenses: list[dict] = json.load(file)

    except:

        expenses = []

    if not expenses:

        print("No expenses found.")

        return

    summary: dict[str, float] = {}

    for expense in expenses:

        category: str = expense["category"]

        amount: float = expense["amount"]

        summary[category] = (

            summary.get(category, 0) + amount

        )

    print("\n===== SUMMARY =====")

    for category, total in summary.items():

        print(f"{category}: ₹{total}")

# Read Logs

def read_logs() -> None:

    counts: dict[str, int] = {}

    try:

        with open("log.txt", "r") as file:

            for line in file:

                parts: list[str] = line.split("|")

                if len(parts) >= 2:

                    function_name: str = parts[1].strip()

                    counts[function_name] = (

                        counts.get(function_name, 0) + 1

                    )

    except FileNotFoundError:

        print("No logs found.")

        return

    print("\n===== FUNCTION CALL COUNT =====")

    if not counts:

        print("No function calls recorded.")

        return

    for func, count in counts.items():

        print(f"{func}: {count}")

# Main Menu

def main() -> None:

    while True:

        print("\n========== EXPENSE TRACKER ==========")

        print("1. Add Expense")

        print("2. View All Expenses")

        print("3. Expense Summary")

        print("4. Read Logs")

        print("5. Exit")

        choice: str = input("\nEnter your choice: ")

        if choice == "1":

            category: str = input(

                "Enter category: "

            )

            try:

                amount: float = float(

                    input("Enter amount: ")

                )

                add_expense(category, amount)

            except ValueError:

                print("❌ Invalid amount!")

        elif choice == "2":

            view_all()

        elif choice == "3":

            get_summary()

        elif choice == "4":

            read_logs()

        elif choice == "5":

            print(

                "Thank you for using Expense Tracker!"

            )

            break

        else:

            print("❌ Invalid choice!")

if __name__ == "__main__":

    main()
    