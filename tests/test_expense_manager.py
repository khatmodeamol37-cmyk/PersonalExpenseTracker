
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pytest
from expense import Expense
from expense_manager import ExpenseManager


@pytest.fixture
def manager(tmp_path, monkeypatch):
    # Use a temporary JSON file for testing
    test_file = tmp_path / "test_expenses.json"

    monkeypatch.setattr(
        "file_handler.FILE_NAME",
        str(test_file)
    )

    return ExpenseManager()


def test_add_expense(manager):
    expense = Expense(
        1, "Lunch", 150, "Food", "2026-12-09"
    )

    manager.add_expense(expense)

    assert len(manager.expenses) == 1
    assert manager.expenses[0].title == "Lunch"


def test_view_expenses(manager, capsys):
    expense = Expense(
        1, "Lunch", 150, "Food", "2026-12-09"
    )

    manager.add_expense(expense)
    manager.view_expenses()

    output = capsys.readouterr().out

    assert "Lunch" in output
    assert "150" in output


def test_total_expenses(manager, capsys):
    expense1 = Expense(
        1, "Lunch", 150, "Food", "2026-12-09"
    )

    expense2 = Expense(
        2, "Bus", 300, "Travel", "2026-12-09"
    )

    manager.add_expense(expense1)
    manager.add_expense(expense2)

    manager.total_expenses()

    output = capsys.readouterr().out

    assert "450" in output


def test_update_expense(manager):
    expense = Expense(
        1, "Lunch", 150, "Food", "2026-12-09"
    )

    manager.add_expense(expense)

    manager.update_expense(
        1,
        "Dinner",
        200,
        "Food",
        "2026-12-09"
    )

    assert manager.expenses[0].title == "Dinner"
    assert manager.expenses[0].amount == 200


def test_delete_expense(manager):
    expense = Expense(
        1, "Lunch", 150, "Food", "2026-12-09"
    )

    manager.add_expense(expense)
    manager.delete_expense(1)

    assert len(manager.expenses) == 0
