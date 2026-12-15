import unittest
from unittest.mock import patch, mock_open
import main

class TestExpenseTracker(unittest.TestCase):

    @patch("main.add_expense_db")
    @patch("builtins.input", side_effect=["Lunch", "120", "Food"])
    def test_add_expense(self, mock_input, mock_add_expense_db):
        main.add_expense()

        mock_add_expense_db.assert_called_once()

        args = mock_add_expense_db.call_args[0]

        self.assertEqual(args[0], "Lunch")
        self.assertEqual(args[1], 120.0)
        self.assertEqual(args[2], "Food")
        self.assertRegex(args[3], r"\d{4}-\d{2}-\d{2}")

    def test_monthly_report(self):
        with patch("builtins.input", return_value="2026-10"):
            with patch(
                "main.get_expenses_db",
                return_value=[
                    (1, "Lunch", 120.0, "Food", "2026-10-30"),
                    (2, "Dinner", 80.0, "Food", "2026-09-15"),
                ],
            ):
                with patch("builtins.print") as mock_print:
                    main.monthly_report()

        mock_print.assert_any_call(
            "Total expenses for 2026-10: ₹120.00"
        )
    @patch("builtins.open", new_callable=mock_open)
    @patch("builtins.input", side_effect=["Lunch", "abc"])
    def test_invalid_amount_does_not_save(self, mock_input, mock_file):
        main.add_expense()
        mock_file.assert_not_called()
    @patch("builtins.open", new_callable=mock_open)
    @patch("builtins.input", side_effect=["Lunch", "0"])
    def test_zero_amount_does_not_save(self, mock_input, mock_file):
        main.add_expense()
        mock_file.assert_not_called()
    @patch("builtins.open", new_callable=mock_open)
    @patch("builtins.input", side_effect=["", "120", "Food"])
    def test_empty_expense_name_does_not_save(self, mock_input, mock_file):
        main.add_expense()
        mock_file.assert_not_called()
    @patch("builtins.open", new_callable=mock_open)
    @patch("builtins.input", side_effect=["Lunch", "120", ""])
    def test_empty_category_does_not_save(self, mock_input, mock_file):
        main.add_expense()
        mock_file.assert_not_called()
    
    def test_total_expenses(self):
        with patch(
            "main.get_expenses_db",
            return_value=[
                (1, "Lunch", 120.0, "Food", "2026-10-30"),
                (2, "Dinner", 80.0, "Food", "2026-09-15"),
            ],
        ):
            with patch("builtins.print") as mock_print:
                main.total_expenses()

        mock_print.assert_called_with("Total expenses: ₹200.00")
    @patch("builtins.input", return_value="Food")
    @patch("builtins.open", new_callable=mock_open, read_data=
               "Lunch, 120.0, Food, 2026-10-30\n"
               "Bus, 50.0, Travel, 2026-10-30\n")
    @patch("builtins.print")
    def test_filter_by_category(self, mock_print, mock_file, mock_input):
        main.filter_by_category()

        printed_text = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("noodels", printed_text)
        self.assertNotIn("Bus", printed_text)
    @patch("builtins.input", return_value="October-2026")
    @patch("builtins.print")
    def test_invalid_month_format(self, mock_print, mock_input):
        main.monthly_report()

        mock_print.assert_any_call(
            "Invalid month format. Use YYYY-MM."
        )
    def test_total_expenses_empty_database(self):
        with patch("main.get_expenses_db", return_value=[]):
            with patch("builtins.print") as mock_print:
                main.total_expenses()

        mock_print.assert_called_with("No expenses found.")
    def test_update_expense(self):
        from unittest.mock import patch
        import main

        existing_expense = (1, "Lunch", 120.0, "Food", "2026-12-03")

        with patch("main.get_expenses_db", return_value=[existing_expense]), \
             patch("main.update_expense_db") as mock_update, \
             patch("builtins.input", side_effect=["1", "Updated lunch", "150", "Food"]), \
             patch("builtins.print") as mock_print:

            main.update_expense()

            mock_update.assert_called_once_with(
                1, "Updated lunch", 150.0, "Food", "2026-12-03"
            )

            mock_print.assert_any_call("Expense updated successfully!")
    def test_delete_expense(self):
        import main
        from unittest.mock import patch

        existing_expense = (1, "Lunch", 120.0, "Food", "2026-12-03")

        with patch("main.get_expenses_db", return_value=[existing_expense]), \
             patch("main.delete_expense_db", return_value=1) as mock_delete, \
             patch("builtins.input", side_effect=["1", "y"]), \
             patch("builtins.print") as mock_print:

            main.delete_expense()

            mock_delete.assert_called_once_with(1)
            mock_print.assert_any_call("Expense deleted successfully!")
    def test_set_budget(self):
        import main
        from unittest.mock import patch

        with patch("main.set_monthly_budget") as mock_set_budget, \
             patch("builtins.input", side_effect=["2026-12", "6000"]), \
             patch("builtins.print") as mock_print:

            main.set_budget()

            mock_set_budget.assert_called_once_with("2026-12", 6000.0)
            print(mock_print.call_args_list)
    def test_budget_status(self):
        import main
        from unittest.mock import patch

        with patch("main.get_monthly_budget", return_value=6000), \
             patch("main.get_monthly_spending", return_value=2500), \
             patch("builtins.input", return_value="2026-12"), \
             patch("builtins.print") as mock_print:

            main.budget_status()

            mock_print.assert_any_call("Total spent: ₹2500.00")
            mock_print.assert_any_call("Remaining: ₹3500.00")
            mock_print.assert_any_call("You are within your budget.")
    def test_export_expenses_csv(self):
        import main
        import csv
        import os
        from unittest.mock import patch

        expenses = [
            (1, "Lunch", 120.0, "Food", "2026-12-03")
        ]

        with patch("main.get_expenses_db", return_value=expenses), \
             patch("builtins.print"):

            main.export_expenses_csv()

        self.assertTrue(os.path.exists("expenses_export.csv"))

        with open("expenses_export.csv", newline="", encoding="utf-8") as file:
            reader = list(csv.reader(file))

        self.assertEqual(reader[0], ["ID", "Name", "Amount", "Category", "Date"])
        self.assertEqual(reader[1][1], "Lunch")

        os.remove("expenses_export.csv")
    def test_filter_by_date_range(self):
        import main
        from unittest.mock import patch

        expenses = [
            (1, "Lunch", 120.0, "Food", "2026-12-05"),
            (2, "Bus", 40.0, "Travel", "2026-12-08"),
        ]

        with patch("main.get_expenses_by_date_range", return_value=expenses) as mock_db, \
             patch("builtins.input", side_effect=["2026-12-01", "2026-12-10"]), \
             patch("builtins.print") as mock_print:

            main.filter_by_date_range()

            mock_db.assert_called_once_with("2026-12-01", "2026-12-10")
            mock_print.assert_any_call("Total spent: ₹160.00")
    def test_expense_analytics(self):
        import main
        from unittest.mock import patch

        category_totals = [
            ("Food", 3000.0),
            ("Travel", 1000.0),
            ("Shopping", 500.0),
        ]

        with patch("main.get_category_spending", return_value=category_totals), \
             patch("builtins.print") as mock_print:

            main.expense_analytics()

            mock_print.assert_any_call("Total spending: ₹4500.00")
            mock_print.assert_any_call(
                "Highest spending category: Food (₹3000.00)"
            )
            mock_print.assert_any_call("Food: ₹3000.00 (66.7%)")
    def test_show_daily_spending_chart(self):
        import main
        from unittest.mock import patch

        daily_data = [
            ("2026-12-01", 120.0),
            ("2026-12-02", 80.0),
        ]

        with patch("main.get_daily_spending", return_value=daily_data), \
             patch("main.plt.figure"), \
             patch("main.plt.plot"), \
             patch("main.plt.xlabel"), \
             patch("main.plt.ylabel"), \
             patch("main.plt.title"), \
             patch("main.plt.xticks"), \
             patch("main.plt.tight_layout"), \
             patch("main.plt.savefig") as mock_savefig, \
             patch("main.plt.show"):

            main.show_daily_spending_chart()

            mock_savefig.assert_called_once_with(
                "daily_spending_chart.png",
                bbox_inches="tight"
            )
if __name__ == "__main__":
    unittest.main()