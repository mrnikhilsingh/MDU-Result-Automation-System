# excel_handler.py
# Read/write pandas & openpyxl

import pandas as pd
from openpyxl import load_workbook


def load_excel_data(excel_file):
    df = pd.read_excel(excel_file)
    wb = load_workbook(excel_file)
    ws = wb.active
    return df, wb, ws


def update_excel_row(ws, row_idx, student_result):
    headers = [cell.value for cell in ws[1]]

    for col_idx, header in enumerate(headers, start=1):
        if header in student_result:
            ws.cell(row=row_idx + 2, column=col_idx, value=student_result[header])


def save_excel_file(wb, output_file):
    wb.save(output_file)
