"""
MAC 108 - Introduction to Python Programming

Project: Budget Tracker for Programmers
with Freelance Income

Description:
This application helps programmers manage
their salary, freelance income, expenses,
monthly budgets and currency conversion.
"""
# Import required libraries

import requests
import json
import math

from datetime import datetime
# Fixed income categories

INCOME_CATEGORIES = (
    "Salary",
    "Freelance Projects",
    "Technical Support",
    "Consulting"
)

# Fixed expense categories

EXPENSE_CATEGORIES = (
    "Rent",
    "Utilities",
    "Groceries",
    "Internet",
    "Software",
    "Equipment",
    "Other"
)
# Class 1: Transaction

class Transaction:

    def __init__(self, amount, category,
                 transaction_type, date, description):

        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type
        self.date = date
        self.description = description

    def __str__(self):
        return (
            f"{self.date} | "
            f"{self.transaction_type} | "
            f"{self.category} | "
            f"${self.amount:.2f} | "
            f"{self.description}"
        )
        
# Class 2: BudgetManager

class BudgetManager:

    def __init__(self):
        self.transactions = []
        self.categories_used = set()
        self.dates_used = set()
        self.monthly_budget = 0

    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        self.categories_used.add(transaction.category)
        self.dates_used.add(transaction.date)

    def calculate_totals(self):
        total_income = 0
        total_expenses = 0

        for transaction in self.transactions:
            if transaction.transaction_type == "income":
                total_income += transaction.amount

            elif transaction.transaction_type == "expense":
                total_expenses += transaction.amount

        return total_income, total_expenses

    def get_net_balance(self):
        income, expenses = self.calculate_totals()
        return income - expenses

    def set_budget(self, amount):
        self.monthly_budget = amount

# Input validation and crash prevention

def get_valid_amount():
    while True:
        try:
            amount = float(input("Enter amount: $"))

            if not math.isfinite(amount) or amount <= 0:
                print("Please enter a positive amount.")
                continue

            return amount

        except ValueError:
            print("Invalid input. Please enter a number.")

# Category selection function

def select_category(categories):
    while True:
        print("\nAvailable categories:")

        for number, category in enumerate(categories, start=1):
            print(f"{number}. {category}")

        try:
            choice = int(input("Select a category: "))

            if 1 <= choice <= len(categories):
                return categories[choice - 1]

            print("Invalid category. Please try again.")

        except ValueError:
            print("Please enter a valid number.")

# Option 1: Add income

def add_income(manager):
    print("\n--- Add Income ---")

    category = select_category(INCOME_CATEGORIES)
    amount = get_valid_amount()

    description = input("Enter income description: ")

    date = datetime.now().strftime("%Y-%m-%d")

    transaction = Transaction(
        amount,
        category,
        "income",
        date,
        description
    )

    manager.add_transaction(transaction)

    print("Income added successfully!")
    
# Option 2: Add expenses

def add_expense(manager):
    print("\n--- Add Expenses ---")

    category = select_category(EXPENSE_CATEGORIES)
    amount = get_valid_amount()

    description = input("Enter expense description: ")

    date = datetime.now().strftime("%Y-%m-%d")

    transaction = Transaction(
        amount,
        category,
        "expense",
        date,
        description
    )

    manager.add_transaction(transaction)

    print("Expense added successfully!")
    
# Option 3: Set monthly budget

def set_monthly_budget(manager):
    print("\n--- Set Monthly Budget ---")

    amount = get_valid_amount()

    manager.set_budget(amount)

    print(f"Monthly budget set to ${amount:.2f}")
    
# Option 4: View financial summary

def show_summary(manager):
    print("\n--- Financial Summary ---")

    income, expenses = manager.calculate_totals()
    balance = manager.get_net_balance()

    print(f"Total income: ${income:.2f}")
    print(f"Total expenses: ${expenses:.2f}")
    print(f"Net balance: ${balance:.2f}")

    current_month = datetime.now().strftime("%Y-%m")

    monthly_expenses = 0

    for transaction in manager.transactions:
        if transaction.transaction_type == "expense":
            if transaction.date.startswith(current_month):
                monthly_expenses += transaction.amount

    print(f"Current month expenses: ${monthly_expenses:.2f}")

    if manager.monthly_budget > 0:
        remaining = manager.monthly_budget - monthly_expenses

        print(f"Monthly budget: ${manager.monthly_budget:.2f}")
        print(f"Remaining budget: ${remaining:.2f}")

        if remaining < 0:
            print("WARNING: You have exceeded your monthly budget!")

        elif remaining == 0:
            print("You have reached your monthly budget.")

        else:
            print("You are within your monthly budget.")

    else:
        print("No monthly budget has been set.")

    if balance < 0:
        print("WARNING: Your expenses exceed your income!")
        

# Option 5: Convert currency

def convert_currency(manager):
    print("\n--- Currency Conversion ---")

    balance = manager.get_net_balance()

    print(f"Current balance: ${balance:.2f} USD")

    currency = input("Enter currency code (EUR, GBP, JPY): ").strip().upper()

    url = "https://open.er-api.com/v6/latest/USD"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        rates = data["rates"]

        if currency in rates:
            rate = rates[currency]
            converted_balance = balance * rate

            print(f"Exchange rate: {rate}")
            print(f"Converted balance: {converted_balance:.2f} {currency}")

        else:
            print("Invalid or unsupported currency.")

    except requests.exceptions.RequestException:
        print("Unable to connect to the currency API. Try again later.")

    except (KeyError, ValueError, TypeError):
        print("Unable to process currency exchange data.")
        
# Option 6: View and filter transaction history

def view_transactions(manager):
    print("\n--- Transaction History ---")

    if not manager.transactions:
        print("No transactions found.")
        return

    while True:
        print("\n1. View All Transactions")
        print("2. View Income Only")
        print("3. View Expenses Only")
        print("4. Filter by Category")
        print("5. Return to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            filtered_transactions = manager.transactions

        elif choice == "2":
            filtered_transactions = [
                transaction
                for transaction in manager.transactions
                if transaction.transaction_type == "income"
            ]

        elif choice == "3":
            filtered_transactions = [
                transaction
                for transaction in manager.transactions
                if transaction.transaction_type == "expense"
            ]

        elif choice == "4":
            print("\nAvailable categories:")

            for category in sorted(manager.categories_used):
                print(f"- {category}")

            selected_category = input(
                "Enter category: "
            ).strip().lower()

            filtered_transactions = [
                transaction
                for transaction in manager.transactions
                if transaction.category.lower() == selected_category
            ]

        elif choice == "5":
            break

        else:
            print("Invalid choice. Please select 1 to 5.")
            continue

        if not filtered_transactions:
            print("No matching transactions found.")
            continue

        print("\n--- Transaction Results ---")

        for number, transaction in enumerate(
            filtered_transactions, start=1
        ):
            print(f"{number}. {transaction}")

        print(f"\nTotal transactions: {len(filtered_transactions)}")

        print("\nCategories used:")
        for category in sorted(manager.categories_used):
            print(f"- {category}")

        print("\nTransaction dates:")
        for date in sorted(manager.dates_used):
            print(f"- {date}")
        

# Save financial data to JSON

def save_data(manager):
    data = {
        "monthly_budget": manager.monthly_budget,
        "transactions": []
    }

    for transaction in manager.transactions:
        data["transactions"].append({
            "amount": transaction.amount,
            "category": transaction.category,
            "transaction_type": transaction.transaction_type,
            "date": transaction.date,
            "description": transaction.description
        })

    try:
        with open("transactions.json", "w") as file:
            json.dump(data, file, indent=4)

        return True

    except OSError:
        print("Error: Unable to save financial data.")
        return False
    
    
# Load financial data from JSON

def load_data(manager):
    try:
        with open("transactions.json", "r") as file:
            data = json.load(file)

        manager.monthly_budget = data.get("monthly_budget", 0)

        for item in data.get("transactions", []):
            transaction = Transaction(
                item["amount"],
                item["category"],
                item["transaction_type"],
                item["date"],
                item["description"]
            )

            manager.add_transaction(transaction)

    except FileNotFoundError:
        print("Starting with a new financial record.")

    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        print("Unable to load financial data.")
   

# Option 7: Exit application

def exit_application(manager):
    if save_data(manager):
        print("\nFinancial data saved successfully!")
        print("Thank you for using Programmers with Freelance Income Financial Tracker!")
        print("Goodbye!")
        return True

    print("Data was not saved. Please try again.")
    return False

# Interactive main menu

def main():
    manager = BudgetManager()

    load_data(manager)

    while True:
        print("\n==================================")
        print("   Programmers with FREELANCE Income FINANCIAL TRACKER")
        print("==================================")
        print("1. Add Income")
        print("2. Add Expenses")
        print("3. Set Monthly Budget")
        print("4. View Financial Summary")
        print("5. Convert Currency")
        print("6. View Transaction History")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_income(manager)

        elif choice == "2":
            add_expense(manager)

        elif choice == "3":
            set_monthly_budget(manager)

        elif choice == "4":
            show_summary(manager)

        elif choice == "5":
            convert_currency(manager)

        elif choice == "6":
            view_transactions(manager)

        elif choice == "7":
            if exit_application(manager):
                break

        else:
            print("Invalid choice. Please select 1 to 7.")
            
# Program entry point

if __name__ == "__main__":
    main()
         