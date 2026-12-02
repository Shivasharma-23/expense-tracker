
import unittest
from unittest.mock import patch, mock_open
import main


class TestExpenseTracker(unittest.TestCase):

    @patch("builtins.open", new_callable=mock_open)
    @patch("builtins.input", side_effect=["Lunch", "120", "Food"])
    def test_add_expense(self, mock_input, mock_file):
        main.add_expense()

        mock_file().write.assert_called_once()
        saved_data = mock_file().write.call_args[0][0]

        self.assertIn("Lunch, 120.0, Food", saved_data)


    def test_monthly_report(self):
        with patch("builtins.input", return_value="2026-10"):
            with patch(
                "builtins.open",
                mock_open(read_data=
                    "Lunch, 120.0, Food, 2026-10-30\n"
                    "Dinner, 80.0, Food, 2026-09-15\n"
                )
            ):
                with patch("builtins.print") as mock_print:
                    main.monthly_report()

        mock_print.assert_any_call(
            "Total expenses for 2026-10: ₹120.00"
        )

if __name__ == "__main__":
    unittest.main()
