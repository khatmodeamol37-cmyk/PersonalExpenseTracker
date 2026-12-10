
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from expense import Expense
def test_expense_creation():

    expense = Expense(
        1,
        "Lunch",
        150,
        "Food",
        "2026-12-09"
    )

    assert expense.expense_id == 1
    assert expense.title == "Lunch"
    assert expense.amount == 150
    assert expense.category == "Food"
    assert expense.date == "2026-12-09"
