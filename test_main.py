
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


if __name__ == "__main__":
    unittest.main()
