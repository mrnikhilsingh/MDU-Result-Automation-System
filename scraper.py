import time
import re
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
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
            name = wait.until(
                EC.presence_of_element_located(
                    (
                        By.ID,
                        "lblStudentName",
                    )
                )
            ).text.strip()

            father = wait.until(
                EC.presence_of_element_located(
                    (
                        By.ID,
                        "lblFatherName",
                    )
                )
            ).text.strip()

            result["CANDIDATE'S NAME"] = name
            result["FATHER'S NAME"] = father

        except:
            print("⚠️ Name extraction failed")

        # -------- SUBJECT TABLE --------
        # Combine tag name with class dots
        table = wait.until(
            EC.presence_of_element_located(
                (
                    By.CSS_SELECTOR,
                    "table.format.content.table_mdm.border.border_with1px",
                )
            )
        )
        rows = table.find_elements(By.TAG_NAME, "tr")

        for r in rows[1:]:  # skip header
            try:
                cols = r.find_elements(By.TAG_NAME, "td")

                # Skip invalid / empty / summary rows
                if len(cols) < 2:
                    continue

                subject_raw = cols[0].text.strip()

                if not subject_raw:
                    continue

                # Skip rows like Result / Reappear / Total
                if (
                    "Result" in subject_raw
                    or "Reappear" in subject_raw
                    or "Total" in subject_raw
                ):
                    continue

                parts = subject_raw.split()

                if not parts:
                    continue

                subject_code = parts[0]

                total_text = cols[-1].text.strip()

                # Extract numeric marks from both:
                # PASS: 057 B+ 07.00
                # FAIL: 036F F
                match = re.search(r"\d+", total_text)

                if match:
                    marks_num = int(match.group())
                    is_fail = bool(re.search(r"\d+F", total_text))
                    marks_value = f"{marks_num} F" if is_fail else marks_num

                    # Minor Subject
                    if subject_code.endswith("MI01"):
                        result["MINOR"] = marks_value

                    # MDC Subject
                    elif subject_code.endswith("MD01"):
                        result["MDC"] = marks_value

                    # Regular subjects
                    else:
                        result[subject_code] = marks_value

                    # If any subject contains F → overall REP
                    if is_fail:
                        result["TOTAL"] = "REP"

            except Exception:
                continue

        # -------- TOTAL MARKS --------
        try:
            # Only fetch total if not already marked FAIL
            if result.get("TOTAL") != "FAIL":
                total_marks = wait.until(
                    EC.presence_of_element_located((By.ID, "rptMarks_ctl08_lblTotal"))
                ).text.strip()

                result["TOTAL"] = int(total_marks)

        except:
            # If total row missing, student is likely FAIL
            result["TOTAL"] = "REP"

        # Remove duplicate Total key if present
        result.pop("Total", None)

    except Exception as e:
        print("❌ Extraction Error:", e)

    return result


# -------- SAFE CLICK FUNCTION --------
def safe_click(wait, by, value, retries=3):
    for i in range(retries):
        try:
            wait.until(EC.element_to_be_clickable((by, value))).click()
            return True
        except:
            time.sleep(2)
    return False


# -------- LOAD EXCEL --------
df = pd.read_excel(EXCEL_FILE)
wb = load_workbook(EXCEL_FILE)
ws = wb.active

# -------- START DRIVER --------
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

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
    time.sleep(1)

    try:
        # Enter details
        driver.find_element(By.ID, "txtRollNo").send_keys(roll_no)
        driver.find_element(By.ID, "txtRegistrationNo").send_keys(reg_no)

        # Click buttons
        wait.until(EC.element_to_be_clickable((By.ID, "cmdbtnProceed"))).click()

        wait.until(EC.element_to_be_clickable((By.ID, "imgComfirm"))).click()

        wait.until(EC.presence_of_element_located((By.ID, "rptMain_ctl01_lnkView")))
        wait.until(EC.element_to_be_clickable((By.ID, "rptMain_ctl01_lnkView"))).click()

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
