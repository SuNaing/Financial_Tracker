# Programmer with Freelance Income Budget Tracker
# Formal Software Testing

from finance_tracker import Transaction, BudgetManager


# Test 1: Income calculation

def test_income():
    manager = BudgetManager()

    manager.add_transaction(
        Transaction(500, "Salary", "income",
                    "2026-12-10", "Weekly salary")
    )

    income, expenses = manager.calculate_totals()

    assert income == 500
    assert expenses == 0

    print("Test 1 passed: Income calculation")


# Test 2: Expense calculation

def test_expense():
    manager = BudgetManager()

    manager.add_transaction(
        Transaction(200, "Rent", "expense",
                    "2026-12-10", "Rent payment")
    )

    income, expenses = manager.calculate_totals()

    assert income == 0
    assert expenses == 200

    print("Test 2 passed: Expense calculation")


# Test 3: Net balance calculation

def test_net_balance():
    manager = BudgetManager()

    manager.add_transaction(
        Transaction(500, "Salary", "income",
                    "2026-12-10", "Salary")
    )

    manager.add_transaction(
        Transaction(200, "Rent", "expense",
                    "2026-12-10", "Rent")
    )

    assert manager.get_net_balance() == 300

    print("Test 3 passed: Net balance calculation")


# Test 4: Monthly budget

def test_monthly_budget():
    manager = BudgetManager()

    manager.set_budget(1000)

    assert manager.monthly_budget == 1000

    print("Test 4 passed: Monthly budget")


# Test 5: Unique categories and dates

def test_unique_records():
    manager = BudgetManager()

    manager.add_transaction(
        Transaction(500, "Salary", "income",
                    "2026-12-10", "Salary")
    )

    manager.add_transaction(
        Transaction(300, "Salary", "income",
                    "2026-12-10", "Extra salary")
    )

    assert len(manager.categories_used) == 1
    assert len(manager.dates_used) == 1
    assert len(manager.transactions) == 2

    print("Test 5 passed: Unique categories and dates")


# Run all tests

if __name__ == "__main__":
    test_income()
    test_expense()
    test_net_balance()
    test_monthly_budget()
    test_unique_records()

    print("\nAll tests passed successfully!")