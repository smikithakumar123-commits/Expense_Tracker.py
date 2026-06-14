import json
import os

FILE_NAME = "expenses.json"


# Load expenses
def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)


# Save expenses
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# Add expense
def add_expense(expenses):
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    expense = {
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added successfully!")


# View expenses
def view_expenses(expenses):
    if not expenses:
        print("view expense")
        print("No expense found.")
        return

    for i, exp in enumerate(expenses):
        print(i, exp["category"], "-", exp["amount"])


# Total expense
def total_expense(expenses):
    print("total expense")
    total = sum(exp["amount"] for exp in expenses)
    print("Total Expense:", total)


# Delete expense
def delete_expense(expenses):
    view_expenses(expenses)
    index = int(input("Enter index to delete: "))

    if 0 <= index < len(expenses):
        removed = expenses.pop(index)
        save_expenses(expenses)
        print("Deleted:", removed)
    else:
        print("Invalid index")


# Search expense
def search_expense(expenses):
    key = input("Enter category to search: ")

    found = False
    for exp in expenses:
        if exp["category"].lower() == key.lower():
            print(exp)
            found = True

    if not found:
        print("No matching expense found")


# Main menu
def main():
    expenses = load_expenses()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Delete Expense")
        print("5. Search Expense")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            total_expense(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            search_expense(expenses)
        elif choice == "6":
            print("Exiting... Bye!")
            break
        else:
            print("Invalid choice, try again")


if __name__ =="__main__":
    main()