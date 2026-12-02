from datetime import datetime


def add_expense():
    expense_name = input("Enter expense name: ").strip()

    if not expense_name:
        print("Expense name cannot be empty.")
        return

    try:
        amount = float(input("Enter amount in rupees: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    print("Categories: Food, Travel, Shopping, Other")
    category = input("Enter category: ").strip().title()

    if not category:
        print("Category cannot be empty.")
        return

    date = datetime.now().strftime("%Y-%m-%d")

    with open("expenses.txt", "a") as file:
        file.write(f"{expense_name}, {amount}, {category}, {date}\n")

    print("Expense saved successfully!")
    print("Date:", date)

def view_expenses():
    try:
        with open("expenses.txt", "r") as file:
            lines = file.readlines()

        if not lines:
            print("No expenses found.")
            return

        print("\n--- All Expenses ---")

        for line in lines:
            parts = line.strip().split(", ")

            name = parts[0]
            amount = parts[1]
            category = parts[2] if len(parts) > 2 else "Uncategorized"
            date = parts[3] if len(parts) > 3 else "Unknown"

            print(
                f"Name: {name} | Amount: ₹{amount} | "
                f"Category: {category} | Date: {date}"
            )

    except FileNotFoundError:
        print("No expenses found. Add an expense first.")

def filter_by_category():
    category = input("Enter category to search: ").strip().lower()

    try:
        with open("expenses.txt", "r") as file:
            found = False

            print(f"\n--- {category.title()} Expenses ---")

            for line in file:
                parts = line.strip().split(", ")

                if len(parts) >= 3 and parts[2].lower() == category:
                    print(f"Name: {parts[0]} | Amount: ₹{parts[1]} | Category: {parts[2]}")
                    found = True

            if not found:
                print("No expenses found in this category.")

    except FileNotFoundError:
        print("No expenses found. Add an expense first.")

def total_expenses():
    total = 0

    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                parts = line.strip().split(", ")
                total += float(parts[1])

        print(f"Total expenses: ₹{total:.2f}")

    except FileNotFoundError:
        print("No expenses found.")

def monthly_report():
    month = input("Enter month (YYYY-MM), e.g. 2026-10: ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format. Use YYYY-MM.")
        return

    total = 0
    found = False

    try:
        with open("expenses.txt", "r") as file:
            print(f"\n--- Expense Report: {month} ---")

            for line in file:
                parts = line.strip().split(", ")

                if len(parts) >= 4 and parts[3].startswith(month):
                    total += float(parts[1])
                    found = True

        if found:
            print(f"Total expenses for {month}: ₹{total:.2f}")
        else:
            print("No expenses found for this month.")

    except FileNotFoundError:
        print("No expense records found.")

def main():
    print("=== Expense Tracker ===")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Filter By Category")
    print("5. Monthly Report")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        filter_by_category()
    elif choice == "5":
        monthly_report()
    else:
        print("Invalid option!")


if __name__ == "__main__":
    main()
