import json

from datetime import datetime

# Decorator

def log_call(func):

    def wrapper(*args, **kwargs):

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

def add_expense(category, amount):

    try:

        with open("expenses.json", "r") as file:

            expenses = json.load(file)

    except:

        expenses = []

    expense = {

        "category": category,

        "amount": amount

    }

    expenses.append(expense)

    with open("expenses.json", "w") as file:

        json.dump(expenses, file, indent=2)

    print("✅ Expense added successfully!")

# View All Expenses

@log_call

def view_all():

    try:

        with open("expenses.json", "r") as file:

            expenses = json.load(file)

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

# Summary

@log_call

def get_summary():

    try:

        with open("expenses.json", "r") as file:

            expenses = json.load(file)

    except:

        expenses = []

    if not expenses:

        print("No expenses found.")

        return

    summary = {}

    for expense in expenses:

        category = expense["category"]

        amount = expense["amount"]

        summary[category] = (

            summary.get(category, 0) + amount

        )

    print("\n===== SUMMARY =====")

    for category, total in summary.items():

        print(f"{category}: ₹{total}")

# Read Logs

def read_logs():

    counts = {}

    try:

        with open("log.txt", "r") as file:

            for line in file:

                parts = line.split("|")

                if len(parts) >= 2:

                    function_name = parts[1].strip()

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

while True:

    print("\n========== EXPENSE TRACKER ==========")

    print("1. Add Expense")

    print("2. View All Expenses")

    print("3. Expense Summary")

    print("4. Read Logs")

    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        category = input("Enter category: ")

        try:

            amount = float(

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

        print("Thank you for using Expense Tracker!")

        break

    else:

        print("❌ Invalid choice!")