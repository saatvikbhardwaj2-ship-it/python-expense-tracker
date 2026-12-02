
expenses = []

def add_expense():
    name = input("Enter expense name: ")

    try:
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")

        expense = {
            "name": name,
            "amount": amount,
            "category": category
        }

        expenses.append(expense)
        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount.")

def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    for expense in expenses:
        print(
            f"{expense['name']} - "
            f"Rs. {expense['amount']:.2f} - "
            f"{expense['category']}"
        )

def total_expenses():
    total = sum(item["amount"] for item in expenses)
    print(f"Total expenses: Rs. {total:.2f}")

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
