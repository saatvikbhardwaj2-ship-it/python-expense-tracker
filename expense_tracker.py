
import json
import os

# Load previous expenses
def load_expenses():
    if os.path.exists("expenses.json"):
        try:
            with open("expenses.json", "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            print("Warning: Expense file is damaged.")
            return []

    return []


# Save expenses permanently
def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)


# Load data when program starts
expenses = load_expenses()


# Add a new expense
def add_expense():
    name = input("Enter expense name: ").strip()

    if not name:
        print("Expense name cannot be empty.")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        category = input("Enter category: ").strip()

        if not category:
            print("Category cannot be empty.")
            return

        expense = {
            "name": name,
            "amount": amount,
            "category": category
        }

        expenses.append(expense)
        save_expenses()

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount.")


# Display all expenses
def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    print("\n--- EXPENSE HISTORY ---")

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['name']} | "
            f"Rs. {expense['amount']:.2f} | "
            f"{expense['category']}"
        )


# Calculate total expenses
def total_expenses():
    total = sum(item["amount"] for item in expenses)

    print(f"Total expenses: Rs. {total:.2f}")


# Main program
while True:
    print("\n--- EXPENSE TRACKER ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Try again.")
