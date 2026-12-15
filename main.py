import csv
import matplotlib.pyplot as plt
from database import get_category_spending, get_daily_spending
from datetime import datetime
from database import update_expense_db, set_monthly_budget, get_monthly_budget, get_monthly_spending
from database import create_database, add_expense_db, get_expenses_db, update_expense_db, delete_expense_db
from database import (
    get_expenses_by_date_range, get_category_spending)
import logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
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

    add_expense_db(expense_name, amount, category, date)

    logging.info("Expense added successfully")
    print("Date:", date)

def view_expenses():
    expenses = get_expenses_db()

    if not expenses:
        print("No expenses found.")
        return

    print("\n--- All Expenses ---")

    for expense in expenses:
        print(
            f"ID: {expense[0]} | "
            f"Name: {expense[1]} | "
            f"Amount: ₹{expense[2]} | "
            f"Category: {expense[3]} | "
            f"Date: {expense[4]}"
        )

def filter_by_category():
    category = input("Enter category to search: ").strip().lower()

    expenses = get_expenses_db()

    found = False

    print(f"\n--- {category.title()} Expenses ---")

    for expense in expenses:
        if expense[3].lower() == category:
            print(
                f"Name: {expense[1]} | "
                f"Amount: ₹{expense[2]} | "
                f"Category: {expense[3]} | "
                f"Date: {expense[4]}"
            )
            found = True

    if not found:
        print("No expenses found in this category.")

def total_expenses():
    expenses = get_expenses_db()

    if not expenses:
        print("No expenses found.")
        return

    total = sum(expense[2] for expense in expenses)

    print(f"Total expenses: ₹{total:.2f}")

def monthly_report():
    month = input("Enter month (YYYY-MM), e.g. 2026-12: ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format. Use YYYY-MM.")
        return

    expenses = get_expenses_db()

    monthly_total = 0
    found = False

    for expense in expenses:
        if expense[4].startswith(month):
            monthly_total += expense[2]
            found = True

    if found:
        print(f"Total expenses for {month}: ₹{monthly_total:.2f}")
    else:
        print("No expenses found for this month.")
def update_expense():
    expenses = get_expenses_db()
    if not expenses:
        print("No expenses found.")
        return

    try:
        expense_id = int(input("Enter expense ID to update: "))
    except ValueError:
        print("Invalid ID.")
        return
    existing = next(
        (expense for expense in expenses if expense[0] == expense_id),
        None
    )

    if existing is None:
        print("Expense ID not found.")
        return

    name = input(f"Enter new name [{existing[1]}]: ").strip()
    amount_input = input(f"Enter new amount [{existing[2]}]: ").strip()
    category = input(f"Enter new category [{existing[3]}]: ").strip()

    name = name or existing[1]
    category = category or existing[3]
    try:
        amount = float(amount_input) if amount_input else existing[2]
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount.")
        return

    updated = update_expense_db(
        expense_id, name, amount, category, existing[4]
    )

    if updated:
        print("Expense updated successfully!")
    else:
        print("Expense could not be updated.")
def delete_expense():
    expenses = get_expenses_db()

    if not expenses:
        print("No expenses found.")
        return
    try:
        expense_id = int(input("Enter expense ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return
    existing = next(
        (expense for expense in expenses if expense[0] == expense_id),
        None
    )

    if existing is None:
        print("Expense ID not found.")
        return
    confirm = input(
        f"Delete '{existing[1]}' costing ₹{existing[2]}? (y/n): "
    ).strip().lower()

    if confirm != "y":
        print("Deletion cancelled.")
        return
    deleted = delete_expense_db(expense_id)

    if deleted:
        print("Expense deleted successfully!")
    else:
        print("Expense could not be deleted.")
def set_budget():
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format. Use YYYY-MM.")
        return

    try:
        amount = float(input("Enter monthly budget (₹): "))
        if amount <= 0:
            print("Budget must be greater than zero.")
            return
    except ValueError:
        print("Invalid budget amount.")
        return

    set_monthly_budget(month, amount)
    print(f"Budget for {month} set to ₹{amount:.2f}")
def budget_status():
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format. Use YYYY-MM.")
        return

    budget = get_monthly_budget(month)

    if budget is None:
        print(f"No budget set for {month}.")
        return

    spending = get_monthly_spending(month)
    remaining = budget - spending

    print(f"\nBudget for {month}: ₹{budget:.2f}")
    print(f"Total spent: ₹{spending:.2f}")
    print(f"Remaining: ₹{remaining:.2f}")

    if remaining < 0:
        print("Warning: You exceeded your monthly budget!")
    else:
        print("You are within your budget.")
def export_expenses_csv():
    expenses = get_expenses_db()

    if not expenses:
        print("No expenses found to export.")
        return

    with open("expenses_export.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["ID", "Name", "Amount", "Category", "Date"])
        writer.writerows(expenses)

    print("Expenses exported successfully to expenses_export.csv")
def filter_by_date_range():
    start_date = input("Enter start date (YYYY-MM-DD): ").strip()
    end_date = input("Enter end date (YYYY-MM-DD): ").strip()

    try:
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD.")
        return

    if start > end:
        print("Start date cannot be after end date.")
        return

    expenses = get_expenses_by_date_range(start_date, end_date)

    if not expenses:
        print("No expenses found in this date range.")
        return

    total = 0

    print(f"\nExpenses from {start_date} to {end_date}"
    )
    for expense in expenses:
        print(
            f"ID: {expense[0]} | {expense[1]} | "
            f"₹{expense[2]:.2f} | {expense[3]} | {expense[4]}"
        )
        total += expense[2]

    print(f"Total spent: ₹{total:.2f}")
def expense_analytics():
    category_totals = get_category_spending()

    if not category_totals:
        print("No expenses found.")
        return

    total_spending = sum(amount for _, amount in category_totals)
    highest_category, highest_amount = category_totals[0]

    print("\n===== Expense Analytics =====")
    print(f"Total spending: ₹{total_spending:.2f}")
    print(f"Highest spending category: {highest_category} (₹{highest_amount:.2f})")
    print("\nCategory Breakdown:")

    for category, amount in category_totals:
        percentage = (amount / total_spending) * 100
        print(f"{category}: ₹{amount:.2f} ({percentage:.1f}%)")
def show_category_pie_chart():
    category_data = get_category_spending()

    if not category_data:
        print("No expense data available for chart.")
        return

    categories = [item[0] for item in category_data]
    amounts = [item[1] for item in category_data]

    plt.figure(figsize=(8, 8))
    plt.pie(amounts, labels=categories, autopct="%1.1f%%")
    plt.title("Expenses by Category")
    plt.savefig("category_pie_chart.png", bbox_inches="tight")
    plt.show()
def show_category_bar_chart():
    category_data = get_category_spending()

    if not category_data:
        print("No expense data available for chart.")
        return

    categories = [item[0] for item in category_data]
    amounts = [item[1] for item in category_data]

    plt.figure(figsize=(10, 6))
    plt.bar(categories, amounts)
    plt.xlabel("Category")
    plt.ylabel("Amount Spent")
    plt.title("Spending by Category")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("category_bar_chart.png", bbox_inches="tight")
    plt.show()
def show_daily_spending_chart():
    daily_data = get_daily_spending()

    if not daily_data:
        print("No expense data available for chart.")
        return

    dates = [item[0] for item in daily_data]
    amounts = [item[1] for item in daily_data]

    plt.figure(figsize=(10, 6))
    plt.plot(dates, amounts, marker="o")
    plt.xlabel("Date")
    plt.ylabel("Amount Spent")
    plt.title("Daily Spending Trend")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("daily_spending_chart.png", bbox_inches="tight")
    plt.show()
def main():
    print("=== Expense Tracker ===")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Filter By Category")
    print("5. Monthly Report")
    print("6. Update Expense")
    print("7. Delete Expense")
    print("8. Set Monthly Budget")
    print("9. View Budget Status")
    print("10. Export Expenses to CSV")
    print("11. Filter Expenses by Date Range")
    print("12. Expense Analytics")
    print("13. Show Category Pie Chart")
    print("14. Show Category Bar Chart")
    print("15. Show Daily Spending Trend")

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
    elif choice == "6":
        update_expense()
    elif choice == "7":
        delete_expense()
    elif choice == "8":
        set_budget()
    elif choice == "9":
        budget_status()
    elif choice == "10":
        export_expenses_csv()
    elif choice == "11":
        filter_by_date_range()
    elif choice == "12":
        expense_analytics()
    elif choice == "13":
        show_category_pie_chart()
    elif choice == "14":
        show_category_bar_chart()
    elif choice == "15":
        show_daily_spending_chart()
    else:
        print("Invalid option!")

if __name__ == "__main__":
    create_database()
    logging.info("Expense Tracker application started")
    main()