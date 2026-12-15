import sqlite3

def create_database():
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL  
        )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS budgets (
        month TEXT PRIMARY KEY,
        amount REAL NOT NULL
        )
    """)
    connection.commit()
    connection.close()
def add_expense_db(name, amount, category, date):
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO expenses (name, amount, category, date)
        VALUES (?, ?, ?, ?)
    """, (name, amount, category, date))
    connection.commit()
    connection.close()
def get_expenses_db():
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id, name, amount, category, date FROM expenses"
    )

    expenses = cursor.fetchall()
    connection.close()

    return expenses
def update_expense_db(expense_id, name, amount, category, date):
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE expenses
        SET name = ?, amount = ?, category = ?, date = ?
        WHERE id = ?
        """,
        (name, amount, category, date, expense_id)
    )

    connection.commit()
    updated = cursor.rowcount
    connection.close()

    return updated
def delete_expense_db(expense_id):
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    connection.commit()
    deleted = cursor.rowcount
    connection.close()

    return deleted
def set_monthly_budget(month, amount):
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO budgets (month, amount)
        VALUES (?, ?)
        ON CONFLICT(month)
        DO UPDATE SET amount = excluded.amount
        """,
        (month, amount)
    )

    connection.commit()
    connection.close()


def get_monthly_budget(month):
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT amount FROM budgets WHERE month = ?",
        (month,)
    )

    result = cursor.fetchone()
    connection.close()

    return result[0] if result else None
def get_monthly_spending(month):
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT SUM(amount)
        FROM expenses
        WHERE date LIKE ?
        """,
        (f"{month}%",)
    )

    result = cursor.fetchone()
    connection.close()
def get_expenses_by_date_range(start_date, end_date):
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, name, amount, category, date
        FROM expenses
        WHERE date BETWEEN ? AND ?
        ORDER BY date
        """,
        (start_date, end_date)
    )

    expenses = cursor.fetchall()
    connection.close()

    return expenses
    return result[0] if result[0] is not None else 0
def get_category_spending():
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
        ORDER BY SUM(amount) DESC
    """)

    results = cursor.fetchall()
    connection.close()

    return results
def get_daily_spending():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT date, SUM(amount)
        FROM expenses
        GROUP BY date
        ORDER BY date
    """)

    results = cursor.fetchall()
    conn.close()

    return results

if __name__ == "__main__":
    create_database()
    print("Database created successfully!")
