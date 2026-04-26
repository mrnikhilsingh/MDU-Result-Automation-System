import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from openpyxl import load_workbook

# -------- CONFIG --------
EXCEL_FILE = "Student_Lists.xlsx"
OUTPUT_FILE = "Updated_Result.xlsx"
URL = "https://result.mdu.ac.in/postexam/result.aspx"
# ------------------------


# -------- EXTRACT FUNCTION --------
def extract_full_result(driver):
    result = {}

    try:
        # -------- NAME & FATHER NAME --------
        try:
            name = driver.find_element(By.ID, "lblStudentName").text

            father = driver.find_element(By.ID, "lblFatherName").text

            result["CANDIDATE'S NAME"] = name
            result["FATHER'S NAME"] = father

        except:
            print("⚠️ Name extraction failed")

        # -------- SUBJECT TABLE --------
        # Combine tag name with class dots
        selector = "table.format.content.table_mdm.border.border_with1px"
        table = driver.find_element(By.CSS_SELECTOR, selector)
        rows = table.find_elements(By.TAG_NAME, "tr")

        for r in rows[1:]:  # skip header
            cols = r.find_elements(By.TAG_NAME, "td")

            if len(cols) < 2:
                continue

            subject_code = cols[0].text.strip().split()[0]
            total_text = cols[-1].text.strip()

            # Example: "057 B+ 07.00" → 57
            marks = total_text.split()[0]

            if marks.isdigit():
                result[subject_code] = int(marks)

        # -------- TOTAL MARKS --------
        try:
            total_marks = driver.find_element(By.ID, "rptMarks_ctl08_lblTotal").text

            result["TOTAL"] = int(total_marks)
            result.pop("Total", None)

        except:
            print("⚠️ Total marks not found")

    except Exception as e:
        print("❌ Extraction Error:", e)

    return result


# -------- LOAD EXCEL --------
df = pd.read_excel(EXCEL_FILE)
wb = load_workbook(EXCEL_FILE)
ws = wb.active

# -------- START DRIVER --------
driver = webdriver.Chrome()
driver.get(URL)

# -------- MAIN LOOP --------
for idx, row in df.iterrows():
    # skip rows with missing data
    if pd.isna(row["ROLL NO"]) or pd.isna(row["REG. NO."]):
        print(f"⚠️ Skipping empty row at index {idx}")
        continue

    roll_no = str(int(row["ROLL NO"]))
    reg_no = str(int(row["REG. NO."]))

    print(f"\n🔍 Processing Roll: {roll_no}, Reg: {reg_no}")

    driver.get(URL)
    time.sleep(2)

    try:
        # Enter details
        driver.find_element(By.ID, "txtRollNo").send_keys(roll_no)
        driver.find_element(By.ID, "txtRegistrationNo").send_keys(reg_no)

        time.sleep(2)

        # Click buttons
        driver.find_element(By.ID, "cmdbtnProceed").click()
        time.sleep(4)

        driver.find_element(By.ID, "imgComfirm").click()
        time.sleep(4)

        driver.find_element(By.ID, "rptMain_ctl01_lnkView").click()
        time.sleep(3)

        # Check if result exists
        if "No Record Found" in driver.page_source:
            print(f"❌ Result not found for {roll_no}")
            continue

        # Extract all data
        student_result = extract_full_result(driver)

        print("✅ Extracted:", student_result)

        # -------- UPDATE EXCEL --------
        headers = [cell.value for cell in ws[1]]

        for col_idx, header in enumerate(headers, start=1):
            if header in student_result:
                ws.cell(row=idx + 2, column=col_idx, value=student_result[header])

    except Exception as e:
        print(f"❌ Error processing {roll_no}: {e}")

# -------- SAVE FILE --------
wb.save(OUTPUT_FILE)
driver.quit()

print("\n🎉 Marks updated successfully!")
