
import json
from expense import Expense

FILE_NAME = "expenses.json"


# Save expenses into JSON file
def save_expenses(expenses):

    expense_data = []

    for expense in expenses:
        expense_dict = {
            "expense_id": expense.expense_id,
            "title": expense.title,
            "amount": expense.amount,
            "category": expense.category,
            "date": expense.date
        }

        expense_data.append(expense_dict)

    with open(FILE_NAME, "w") as file:
        json.dump(expense_data, file, indent=4)

    print("Expenses saved successfully!")


# Load expenses from JSON file
def load_expenses():

    try:
        with open(FILE_NAME, "r") as file:
            expense_data = json.load(file)

        expenses = []

        for data in expense_data:

            expense = Expense(
                data["expense_id"],
                data["title"],
                data["amount"],
                data["category"],
                data["date"]
            )

            expenses.append(expense)

        return expenses

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Invalid JSON file.")
        return []
