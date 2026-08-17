# Personal Expense Tracker

A simple command-line **Personal Expense Tracker** built with Python. The application allows users to record expenses, view expense records, and analyze spending through overall, category-wise, and monthly summaries. Expense data is stored persistently in a JSON file.

## Features

- Add a new expense with amount, category, and date
- Validate expense amounts and dates
- View all recorded expenses
- View overall spending
- View category-wise spending
- View monthly spending
- Automatically save expense data to a JSON file
- Automatically load previously saved expenses when the application starts
- Simple menu-driven command-line interface

## Technologies Used

- **Python 3**
- **JSON** for data storage
- Python standard libraries:
  - `json`
  - `os`
  - `datetime`
  - `collections`

## Project Structure

```text
personal-expense-tracker/
│
├── expense_tracker.py    # Main Python application
├── expenses.json         # Expense data storage
└── README.md             # Project documentation
```

## How to Run

### 1. Install Python

Make sure Python 3 is installed on your computer.

Check your Python installation:

```bash
python --version
```

### 2. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 3. Open the Project Folder

```bash
cd personal-expense-tracker
```

### 4. Run the Application

```bash
python expense_tracker.py
```

## How to Use

After starting the application, you will see a menu with the following options:

```text
========== Personal Expense Tracker ==========
1. Add Expense
2. View All Expenses
3. View Summary
4. Exit
```

### Add Expense

Choose **1** and enter:

- Expense amount
- Expense category
- Expense date

You can press Enter when asked for the date to use today's date automatically.

### View All Expenses

Choose **2** to display all saved expense records with:

- Expense number
- Amount
- Category
- Date

### View Summary

Choose **3** to display:

- Overall spending
- Category-wise spending
- Monthly spending

### Exit

Choose **4** to close the application.

## Data Storage

The application stores expense records in `expenses.json`.

Each expense contains:

```json
{
    "amount": 5000.0,
    "category": "Food",
    "date": "2026-08-17"
}
```

The JSON file allows expense data to remain available when the application is restarted.

## Example

```text
========== Personal Expense Tracker ==========
1. Add Expense
2. View All Expenses
3. View Summary
4. Exit

Enter your choice: 1

Enter amount: ₹500
Enter category (Food/Transport/etc.): Food
Enter date (YYYY-MM-DD) or press Enter for today:

Expense added successfully.
```

## Project Purpose

This project demonstrates practical Python programming concepts including:

- Functions
- Loops
- Conditional statements
- Exception handling
- File handling
- JSON data storage
- Date validation
- Dictionary-based data aggregation
- Command-line application design

## Future Improvements

Possible enhancements for future versions include:

- Edit and delete expenses
- Search and filter expenses
- Expense budgets and spending limits
- Export reports to CSV or Excel
- Data visualization using charts
- User authentication
- Graphical user interface (GUI)
- Database integration

## Author

**Venkat Akhil**

B.Tech Student  
Andhra University

---

If you find this project useful, feel free to explore the repository and provide feedback.
