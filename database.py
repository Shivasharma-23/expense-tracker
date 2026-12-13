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
if __name__ == "__main__":
    create_database()
    print("Database created successfully!")
