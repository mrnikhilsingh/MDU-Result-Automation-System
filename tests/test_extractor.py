# test_extractor.py
# Tests for extractor.py

import unittest
from unittest.mock import Mock, MagicMock
from core.extractor import extract_full_result


class TestExtractor(unittest.TestCase):

    def setUp(self):
        # Mock WebDriverWait
        self.mock_wait = Mock()

    def test_extract_full_result_success(self):
        # Mock successful extraction
        mock_name_element = Mock()
        mock_name_element.text.strip.return_value = "JOHN DOE"
        mock_father_element = Mock()
        mock_father_element.text.strip.return_value = "JANE DOE"

        mock_table = Mock()
        mock_row = Mock()
        mock_col1 = Mock()
        mock_col1.text.strip.return_value = "23BCA402DS01"
        mock_col2 = Mock()
        mock_col2.text.strip.return_value = "057 B+ 07.00"
        mock_row.find_elements.return_value = [mock_col1, Mock(), Mock(), mock_col2]

        mock_table.find_elements.return_value = [Mock(), mock_row]  # header + data row

        mock_total_element = Mock()
        mock_total_element.text.strip.return_value = "419"

        self.mock_wait.until.side_effect = [
            mock_name_element,  # name
            mock_father_element,  # father
            mock_table,  # table
            mock_total_element,  # total
        ]

        result = extract_full_result(self.mock_wait)

        expected = {
            "CANDIDATE'S NAME": "JOHN DOE",
            "FATHER'S NAME": "JANE DOE",
            "23BCA402DS01": 57,
            "TOTAL": 419,
        }

        self.assertEqual(result, expected)

    def test_extract_full_result_no_name(self):
        # Mock extraction without name
        self.mock_wait.until.side_effect = Exception("Element not found")

        result = extract_full_result(self.mock_wait)

        self.assertEqual(result, {})


if __name__ == "__main__":
    unittest.main()
