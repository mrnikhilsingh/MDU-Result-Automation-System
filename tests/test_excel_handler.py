# test_excel_handler.py
# Tests for excel_handler.py

import unittest
import pandas as pd
from unittest.mock import Mock, patch
from core.excel_handler import load_excel_data, update_excel_row, save_excel_file


class TestExcelHandler(unittest.TestCase):

    @patch("core.excel_handler.load_workbook")
    @patch("core.excel_handler.pd.read_excel")
    def test_load_excel_data(self, mock_pd_read, mock_load_wb):
        # Mock pandas and openpyxl
        mock_df = Mock()
        mock_wb = Mock()
        mock_ws = Mock()

        mock_pd_read.return_value = mock_df
        mock_load_wb.return_value = mock_wb
        mock_wb.active = mock_ws

        result_df, result_wb, result_ws = load_excel_data("test.xlsx")

        self.assertEqual(result_df, mock_df)
        self.assertEqual(result_wb, mock_wb)
        self.assertEqual(result_ws, mock_ws)
        mock_pd_read.assert_called_once_with("test.xlsx")
        mock_load_wb.assert_called_once_with("test.xlsx")

    def test_update_excel_row(self):
        mock_ws = Mock()
        mock_cell1 = Mock()
        mock_cell1.value = "ROLL NO"
        mock_cell2 = Mock()
        mock_cell2.value = "CANDIDATE'S NAME"
        mock_ws.__getitem__.return_value = [mock_cell1, mock_cell2]

        student_result = {"CANDIDATE'S NAME": "JOHN DOE"}

        update_excel_row(mock_ws, 0, student_result)

        # Check that cell was updated
        mock_ws.cell.assert_called_with(row=2, column=2, value="JOHN DOE")

    @patch("core.excel_handler.load_workbook")
    def test_save_excel_file(self, mock_load_wb):
        mock_wb = Mock()

        save_excel_file(mock_wb, "output.xlsx")

        mock_wb.save.assert_called_once_with("output.xlsx")


if __name__ == "__main__":
    unittest.main()
