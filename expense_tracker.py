"""
Personal Expense Tracker
Mini Project

Features:
- Add Expense
- View All Expenses
- View Summary (Category-wise, Overall, Monthly)
- Save data to JSON
- Load data from JSON on startup

Author: Venkat Akhil
"""

import json
import os
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.json"


def load_expenses():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    return []


def save_expenses(expenses):
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=4)


def add_expense(expenses):
    while True:
        try:
            amount = float(input("Enter amount: ₹"))
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            break
        except ValueError:
            print("Please enter a valid amount.")

    category = input("Enter category (Food/Transport/etc.): ").strip().title()

    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if not date:
        date = datetime.today().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date. Today's date used.")
            date = datetime.today().strftime("%Y-%m-%d")

    expenses.append({
        "amount": amount,
        "category": category,
        "date": date
    })

    save_expenses(expenses)
    print("Expense added successfully.\n")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found.\n")
        return

    print("\n---------------- Expense Records ----------------")
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. ₹{exp['amount']:.2f} | {exp['category']} | {exp['date']}")
    print()


def view_summary(expenses):
    if not expenses:
        print("No expense data available.\n")
        return

    total = sum(e["amount"] for e in expenses)

    category_total = defaultdict(float)
    monthly_total = defaultdict(float)

    for e in expenses:
        category_total[e["category"]] += e["amount"]
        month = e["date"][:7]
        monthly_total[month] += e["amount"]

    print("\n========== SUMMARY ==========")
    print(f"Overall Spending : ₹{total:.2f}")

    print("\nCategory-wise Spending")
    for cat, amt in category_total.items():
        print(f"{cat:<15} ₹{amt:.2f}")

    print("\nMonthly Spending")
    for month, amt in monthly_total.items():
        print(f"{month} : ₹{amt:.2f}")
    print()


def main():
    expenses = load_expenses()

    print("Previous records loaded:", len(expenses))

    while True:
        print("========== Personal Expense Tracker ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Summary")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_summary(expenses)
        elif choice == "4":
            print("Thank you for using Personal Expense Tracker.")
            break
        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
