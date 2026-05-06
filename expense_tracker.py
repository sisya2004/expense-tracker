import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"


def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []
    
    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


expenses = load_expenses()


def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food, Travel, etc): ")
    description = input("Enter description: ")

    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": date
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("✅ Expense saved!\n")


def view_expenses():
    if not expenses:
        print("No expenses found.\n")
        return

    print("\n📋 All Expenses:")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. ₹{expense['amount']} | {expense['category']} | {expense['description']} | {expense.get('date', 'No Date')}")
    print()


def total_expense():
    total = sum(expense["amount"] for expense in expenses)
    print(f"\n💰 Total Expense: ₹{total}\n")


def category_summary():
    summary = {}

    for expense in expenses:
        cat = expense["category"]
        summary[cat] = summary.get(cat, 0) + expense["amount"]

    print("\n📊 Category-wise Summary:")
    for category, total in summary.items():
        print(f"{category}: ₹{total}")
    print()


def edit_expense():
    view_expenses()
    
    try:
        index = int(input("Enter expense number to edit: ")) - 1
        
        if index < 0 or index >= len(expenses):
            print("❌ Invalid number\n")
            return

        expense = expenses[index]

        print("Leave blank to keep old value")

        new_amount = input(f"New amount ({expense['amount']}): ")
        new_category = input(f"New category ({expense['category']}): ")
        new_description = input(f"New description ({expense['description']}): ")

        if new_amount:
            expense["amount"] = float(new_amount)
        if new_category:
            expense["category"] = new_category
        if new_description:
            expense["description"] = new_description

        save_expenses(expenses)
        print("✅ Expense updated!\n")

    except ValueError:
        print("❌ Invalid input\n")


def delete_expense():
    view_expenses()

    try:
        index = int(input("Enter expense number to delete: ")) - 1

        if index < 0 or index >= len(expenses):
            print("❌ Invalid number\n")
            return

        removed = expenses.pop(index)
        save_expenses(expenses)

        print(f"🗑️ Deleted: ₹{removed['amount']} | {removed['category']}\n")

    except ValueError:
        print("❌ Invalid input\n")


def menu():
    while True:
        print("==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Category Summary")
        print("5. Edit Expense")
        print("6. Delete Expense")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            edit_expense()
        elif choice == "6":
            delete_expense()
        elif choice == "7":
            print("Goodbye 👋")
            break
        else:
            print("❌ Invalid choice\n")


menu()