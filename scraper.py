import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from openpyxl import load_workbook

# -------- CONFIG --------
EXCEL_FILE = "Student_Lists.xlsx"
OUTPUT_FILE = "Updated_Result.xlsx"
URL = "https://result.mdu.ac.in/postexam/result.aspx"
# ------------------------

# Load Excel with pandas
df = pd.read_excel(EXCEL_FILE)
wb = load_workbook(EXCEL_FILE)
ws = wb.active

# Start Selenium (Chrome)
driver = webdriver.Chrome()
driver.get(URL)

for idx, row in df.iterrows():
    roll_no = str(row["Roll Number"])
    reg_no = str(row["Registration Number"])

    # Reload website for each student
    driver.get(URL)
    time.sleep(1)

    # Enter Roll No and Reg No
    driver.find_element(By.ID, "txtrollno").send_keys(roll_no)
    driver.find_element(By.ID, "txtregno").send_keys(reg_no)

    # Click Search Button
    driver.find_element(By.ID, "btnsearch").click()
    time.sleep(2)

    # Extract result table
    try:
        table = driver.find_element(By.ID, "ctl00_ContentPlaceHolder1_grdresult")
        rows = table.find_elements(By.TAG_NAME, "tr")

        for r in rows[1:]:  # skip header row
            cols = r.find_elements(By.TAG_NAME, "td")
            if len(cols) > 1:
                subject_code = cols[0].text.strip()
                marks = cols[2].text.strip()  # assuming marks are in column 3
                # Find column in Excel and update
                for col in ws.iter_rows(min_row=1, max_row=1):
                    for cell in col:
                        if cell.value == subject_code:
                            ws.cell(row=idx + 2, column=cell.column, value=marks)
    except:
        print(f"Result not found for Roll: {roll_no}, Reg: {reg_no}")

# Save Excel
wb.save(OUTPUT_FILE)
driver.quit()
print("✅ Marks updated successfully!")
