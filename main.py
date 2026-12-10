
from expense import Expense
from expense_manager import ExpenseManager
from datetime import datetime


def get_valid_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            return amount

        except ValueError:
            print("Invalid amount! Please enter a number.")

def get_valid_date():
    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date

        except ValueError:
            print("Invalid date! Please use YYYY-MM-DD.")

def get_valid_expense_id():
    while True:
        try:
            expense_id = int(input("Enter expense ID: "))

            if expense_id <= 0:
                print("Expense ID must be greater than zero.")
                continue

            return expense_id

        except ValueError:
            print("Invalid ID! Please enter a valid number.")

def main():

    manager = ExpenseManager()

    while True:

        print("\n================================")
        print("     PERSONAL EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Total Expenses")
        print("6. Filter by Category")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            expense_id = max(
                (expense.expense_id for expense in manager.expenses),
                default=0
            ) + 1

            title = input("Enter expense title: ")
            amount = get_valid_amount()
            category = input("Enter category: ")
            date = get_valid_date()
            expense = Expense(
                expense_id,
                title,
                amount,
                category,
                date
            )

            manager.add_expense(expense)

        elif choice == "2":


            print("\n----- ALL EXPENSES -----")
            manager.view_expenses()

        elif choice == "3":

            expense_id = get_valid_expense_id()

            title = input("Enter new title: ")
            amount = get_valid_amount()
            category = input("Enter new category: ")
            date = get_valid_date()

            manager.update_expense(
                expense_id,
                title,
                amount,
                category,
                date
            )

        elif choice == "4":

            expense_id = get_valid_expense_id()

            manager.delete_expense(expense_id)

        elif choice == "5":

            print("\n----- TOTAL EXPENSES -----")
            manager.total_expenses()

        elif choice == "6":

            category = input("Enter category: ")

            manager.filter_by_category(category)

        elif choice == "7":

            print("Thank you for using Expense Tracker!")
            break

        else:

            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
