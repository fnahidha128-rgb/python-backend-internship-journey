expenses = []
for day in range(1, 8):
    expense = float(input(f"Enter the expense for day {day}: "))
    expenses.append(expense)

total_expenses = sum(expenses)
average  = total_expenses / len(expenses)
highest_expense = max(expenses)
lowest_expense = min(expenses)
print("\nTotal Expenses:", round(total_expenses, 2))
print("Average Daily Expense:", round(average, 2))
print("Highest expense:", highest_expense)
print("Lowest expense:", lowest_expense)