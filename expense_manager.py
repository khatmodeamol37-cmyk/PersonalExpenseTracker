from expense import Expense
from file_handler import save_expenses, load_expenses

class ExpenseManager:
    def __init__(self):
        self.expenses = load_expenses()
        print("Expenses loaded successfully!")

    def add_expense(self,expense):
        self.expenses.append(expense)
        save_expenses(self.expenses)
        print("Expense added successfully!")

    def view_expenses(self):
        if not self.expenses:
            print("no expense found")
            return
        for expense in self.expenses:            
            expense.display_expense()
            print("---------------------------------")

    def total_expenses(self):
        total = 0

        for expense in self.expenses:            
            total += expense.amount

        print("Total Expenses:", total)


    def delete_expense(self,expense_id):
        for expense in self.expenses:
            if expense.expense_id == expense_id:
                self.expenses.remove(expense)
                save_expenses(self.expenses)
                print("Expense deleted successfully!")
                return

        print("Expense not found!")

    def update_expense(self,expense_id,title,amount,category,date):
        for expense in self.expenses:
            if expense.expense_id == expense_id:
                expense.title = title
                expense.amount = amount
                expense.category = category
                expense.date = date

                save_expenses(self.expenses)

                print("Expense update successfully")
                return
        print("Expense not found!")

    def filter_by_category(self, category):
        found = False

        for expense in self.expenses:
            if expense.category.lower() == category.lower():

                expense.display_expense()
                found = True

        if not found:
            print("No expenses found in this category.")


