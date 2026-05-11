# scraper.py
# Selenium student loop & automation

import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from .config import EXCEL_FILE, OUTPUT_FILE, URL, SELENIUM_TIMEOUT
from .browser_utils import safe_click
from .extractor import extract_full_result
from .excel_handler import load_excel_data, update_excel_row, save_excel_file


def process_results(
    input_file=None, output_file=None, log_callback=None, progress_callback=None
):
    # Use default files if not provided
    if input_file is None:
        input_file = EXCEL_FILE
    if output_file is None:
        output_file = OUTPUT_FILE

    # Load Excel data
    df, wb, ws = load_excel_data(input_file)

    # Start driver
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, SELENIUM_TIMEOUT)

    total_students = len(df)
    processed = 0

    # Main loop
    for idx, row in df.iterrows():
        # skip rows with missing data
        if pd.isna(row["ROLL NO"]) or pd.isna(row["REG. NO."]):
            if log_callback:
                log_callback(f"⚠️ Skipping empty row at index {idx}")
            continue

        roll_no = str(int(row["ROLL NO"]))
        reg_no = str(int(row["REG. NO."]))

        if log_callback:
            log_callback(f"\n🔍 Processing Roll: {roll_no}, Reg: {reg_no}")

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
            wait.until(
                EC.element_to_be_clickable((By.ID, "rptMain_ctl01_lnkView"))
            ).click()

            # Check if result exists
            if "No Record Found" in driver.page_source:
                if log_callback:
                    log_callback(f"❌ Result not found for {roll_no}")
                continue

            # Extract all data
            student_result = extract_full_result(wait)

            if log_callback:
                log_callback("✅ Extracted:" + str(student_result))

            # Update Excel
            update_excel_row(ws, idx, student_result)

        except Exception as e:
            if log_callback:
                log_callback(f"❌ Error processing {roll_no}: {e}")

        processed += 1
        if progress_callback:
            progress_callback(processed, total_students)

    # Save file
    save_excel_file(wb, output_file)
    driver.quit()

    if log_callback:
        log_callback("\n🎉 Marks updated successfully!")
