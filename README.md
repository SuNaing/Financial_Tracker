# Budget Tracker for Programmers with Freelance Income

## Course

MAC 108 – Introduction to Python Programming

## Project Overview

This project is a Python command-line budget tracker designed for
programmers who work regular full-time jobs and also earn additional
income through freelance projects.

The application is also useful for freelancers, remote workers,
and individuals who want to manage additional sources of income.

The application allows users to track income, manage expenses,
set monthly budgets, calculate financial balances, and convert
their available balance into international currencies.

## Project Objectives

The purpose of this application is to help programmers manage
multiple sources of income, track personal and professional
expenses, and monitor their financial balance.

The main objectives of this project are:

- Manage regular salary and freelance income.
- Track personal and professional expenses.
- Set and monitor monthly budgets.
- Calculate total income, expenses, and net balance.
- Provide warnings when users exceed their monthly budget.
- Convert financial balances into international currencies.
- Save and retrieve financial records.
- Prevent common application crashes through error handling.

## Application Features

### 1. Add Income

Users can record income from different sources, including:

- Salary
- Freelance Projects
- Technical Support
- Consulting

The application records the income amount, category, date,
and description.

### 2. Add Expenses

Users can record personal and professional expenses, including:

- Rent
- Utilities
- Groceries
- Internet
- Software
- Equipment
- Other expenses

### 3. Set Monthly Budget

Users can set a monthly spending limit to help manage
their expenses and monitor their financial goals.

### 4. View Financial Summary

The application displays:

- Total income
- Total expenses
- Net balance
- Current month expenses
- Monthly budget
- Remaining budget
- Budget status and warning messages

### 5. Convert Currency

Users can convert their available financial balance from
USD into international currencies using a currency exchange API.

Examples of supported currencies include:

- EUR – Euro
- GBP – British Pound
- JPY – Japanese Yen

### 6. View Transaction History

Users can view previously recorded income and expenses,
including transaction dates, categories, amounts,
and descriptions.

The application also displays unique categories,
unique transaction dates, and the total number of transactions.
The transaction history feature also allows users to filter
financial records using the following options:

- View all transactions
- View income only
- View expenses only
- Filter transactions by category
- Return to the main menu

This feature uses list comprehensions, conditional statements,
and input validation to filter financial records.

### 7. Exit and Save Financial Data

The application saves financial records and monthly budget
information into a JSON file before closing.

Previously saved financial records are automatically
loaded when the application starts again.

## Python Concepts Used

- Variables and data types
- Object-Oriented Programming (OOP)
- Classes and objects
- Constructors and methods
- Lists
- Tuples
- Sets
- Dictionaries
- Functions
- For loops and while loops
- Conditional statements
- Exception handling
- REST API integration
- JSON file handling
- String formatting
- Testing with assert statements

## Technologies Used

- Python
- Visual Studio Code
- Python virtual environment
- Requests library
- JSON
- ExchangeRate-API
- Git and GitHub

## Object-Oriented Programming

The application uses two main classes.

### Transaction Class

The Transaction class represents an individual financial record.

Each transaction contains:

- Amount
- Category
- Transaction type
- Date
- Description

### BudgetManager Class

The BudgetManager class manages the financial records
and performs financial calculations.

Its responsibilities include:

- Adding transactions
- Calculating total income
- Calculating total expenses
- Calculating net balance
- Managing the monthly budget
- Tracking unique categories and dates

## Data Structures

The application uses different Python data structures
to organize and manage financial information.

| Data Structure | Purpose |
| --- | --- |
| List | Stores financial transactions |
| Tuple | Stores predefined income and expense categories |
| Set | Stores unique categories and transaction dates |
| Dictionary | Organizes JSON data and currency exchange rates |

## Project Design and Planning

Before developing the application, I created a detailed
project outline that includes data structures, class designs,
program flowcharts, financial calculations, and error-handling
strategies.

[View Project Outline (PDF)](docs/Budget_Tracker_Outline.pdf)

## API Integration

The application uses ExchangeRate-API to retrieve currency
exchange rates from an external REST API.

API endpoint:

https://open.er-api.com/v6/latest/USD

The application sends an HTTP request using the Python
Requests library and receives exchange rates in JSON format.

The exchange rates are stored in a dictionary and used
to convert the user's net balance into a selected currency.

This public API endpoint does not require an API key.

An internet connection is required to retrieve currency
exchange rates.

## Financial Calculations

The application uses the following financial formulas:

### Total Income

Total Income = Sum of all income transactions

### Total Expenses

Total Expenses = Sum of all expense transactions

### Net Balance

Net Balance = Total Income - Total Expenses

### Remaining Monthly Budget

Remaining Budget = Monthly Budget - Current Month Expenses

### Currency Conversion

Converted Balance = Net Balance × Exchange Rate

## Input Validation and Error Handling

The application includes input validation and exception
handling to manage common errors, including:

- Invalid menu choices
- Invalid category selections
- Non-numeric financial amounts
- Negative financial amounts
- Zero financial amounts
- Unsupported currency codes
- API connection errors
- JSON file-handling errors

The application displays appropriate error messages
to help prevent common program crashes.

## Data Storage

The application uses transactions.json to store financial
information locally.

The JSON file contains:

- Monthly budget
- Income records
- Expense records
- Transaction categories
- Transaction dates
- Transaction descriptions

Financial records are saved when the user exits the application
successfully using Option 7.

Previously saved financial records are automatically
loaded when the application starts again.

## Project File Structure

- finance_tracker.py: Main financial tracking application.
- api_test.py: Tests the currency exchange API connection.
- test_finance.py: Contains formal software testing functions.
- transactions.json: Stores local financial records.
- requirements.txt: Contains required Python libraries.
- .gitignore: Excludes private and unnecessary files.
- .env: Optional environment configuration file.
- README.md: Contains project documentation.
- docs/: Contains project design and planning documents.
- venv/: Contains the local Python virtual environment.

## Installation

### Step 1: Install Python

Make sure Python is installed on your computer.

### Step 2: Create a Virtual Environment

Open the terminal inside the project folder and run:

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Required Libraries

```bash
pip install -r requirements.txt
```

## How to Run the Application

Open the terminal inside the project folder and run:

```bash
python finance_tracker.py
```

The application displays the following interactive menu:

```text
===============================================
 Budget Tracker for Programmers with Freelance Income
===============================================

1. Add Income
2. Add Expenses
3. Set Monthly Budget
4. View Financial Summary
5. Convert Currency
6. View Transaction History
7. Exit

Enter your choice:
```

Select a menu option by entering a number between 1 and 7.

## Software Testing

The application was tested using manual testing and
formal software testing with Python assert statements.

Formal testing verifies that the application's financial
calculations and data structures work correctly.

To run the formal tests:

```bash
python test_finance.py
```

### Formal Testing Results

| Test | Result |
| --- | --- |
| Income calculation | Passed |
| Expense calculation | Passed |
| Net balance calculation | Passed |
| Monthly budget | Passed |
| Unique categories and dates | Passed |

All five formal software tests passed successfully.

### Manual Testing Results

| Test | Result |
| --- | --- |
| Main menu functionality | Passed |
| Adding income | Passed |
| Adding expenses | Passed |
| Setting monthly budget | Passed |
| Viewing financial summary | Passed |
| Invalid menu number handling | Passed |
| Invalid menu text handling | Passed |
| JSON data saving | Passed |
| JSON data retrieval | Passed |

### Example Financial Summary

During application testing, the following sample financial
records were used:

| Financial Information | Amount |
| --- | --- |
| Total Income | $9,000.00 |
| Total Expenses | $450.00 |
| Net Balance | $8,550.00 |
| Monthly Budget | $5,000.00 |
| Remaining Budget | $4,550.00 |

The application successfully calculated the financial balance
and determined that the user was within the monthly budget.

## Privacy and Security

The project uses a .gitignore file to prevent private
and unnecessary files from being uploaded to GitHub.

The excluded files and folders include:

- .env
- venv/
- __pycache__/
- transactions.json

Personal financial records are stored locally and should
not be shared publicly.

The application does not provide encryption or user
authentication, so it should not be used to store
highly sensitive financial information.

## Project Status

The main application has been successfully developed.

All seven menu options have been implemented, and all
five formal software tests passed successfully.

Financial calculations, invalid menu input handling,
JSON data saving, and data retrieval have been verified.

The project is ready for final assignment review
and preparation for submission.

## Future Improvements

Possible improvements for future versions include:

- Graphical User Interface (GUI)
- Financial charts and graphs
- Monthly and yearly financial reports
- Editing and deleting transactions
- User authentication
- Encrypted financial data storage
- Exporting financial records to CSV files
- Tracking freelance payment deadlines
- Tracking financial savings goals

## Conclusion

The Budget Tracker for Programmers with Freelance Income
was developed to help programmers, freelancers, and remote
workers manage their income, expenses, and monthly budgets.

The application provides a simple way to organize financial
records, calculate financial balances, monitor spending,
and convert currencies using an external API.

Through this project, I gained practical experience in
Python programming, object-oriented programming, data
structures, REST API integration, financial calculations,
JSON file handling, error handling, and software testing.

This project demonstrates how Python programming can be
used to develop practical solutions for real-world
financial management problems.
