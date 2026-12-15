# Expense Tracker

A command-line expense management application built with Python and SQLite. Track daily spending, manage monthly budgets, analyze expenses, and visualize spending patterns.

## Features

- Add, view, update, and delete expenses
- Validate expense names, amounts, and categories
- Filter expenses by category
- Generate monthly expense reports
- Set monthly budgets and monitor spending
- Filter expenses by date range
- Export expenses to CSV
- View category-wise expense analytics
- Generate category pie charts and bar charts
- Visualize daily spending trends
- Persistent storage using SQLite
- Automated unit tests

## Technologies Used

- Python
- SQLite
- Matplotlib
- CSV
- unittest
- Git and GitHub

## Project Structure

```text
expense-tracker/
├── main.py
├── database.py
├── test_main.py
├── README.md
├── .gitignore
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Shivasharma-23/expense-tracker.git
```

### 2. Navigate into the project

```bash
cd expense-tracker
```

### 3. Install dependency

```bash
python -m pip install matplotlib
```

### 4. Run the application

```bash
python main.py
```

## Run Tests

```bash
python -m unittest -v
```

## Database

The application uses SQLite for persistent expense and budget storage. The database is created locally when the application starts.

## Author

Shiva Sharma

GitHub: [Shivasharma-23](https://github.com/Shivasharma-23)

## Screenshots

### Category Pie Chart
![Category Pie Chart](category_pie_chart.png)

### Category Bar Chart
![Category Bar Chart](category_bar_chart.png)

### Daily Spending Trend
![Daily Spending Trend](daily_spending_chart.png)
