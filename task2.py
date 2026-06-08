# Simple Expense Tracker Application
# This application allows users to manage their expenses by adding, viewing, and removing expenses.
# Features:

# - Add new expenses
def add_expense(expenses):
    try:
        amount = float(input("Enter expense amount: "))

        if amount > 0:
            expenses.append(amount)
            print("Expense added successfully!")
        else:
            print("Amount must be positive.")

    except ValueError:
        print("Please enter a valid amount.")

#- View all expenses
def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
    else:
        print("\nExpenses:")
        for i, expense in enumerate(expenses, start=1):
            print(f"{i}. {expense}")

# View total expenses
def view_total(expenses):
    print("Total Expenses:", sum(expenses))

# Main function to run the Expense Tracker application
def main():
    expenses = []

    while True:
        print("\n------ Expense Tracker ------")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Expenses")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_expense(expenses)

            elif choice == 2:
                view_expenses(expenses)

            elif choice == 3:
                view_total(expenses)

            elif choice == 4:
                print("Goodbye!")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Please enter a valid number.")


main()