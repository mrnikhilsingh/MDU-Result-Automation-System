# extractor.py
# Marks parsing & result logic

import re
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def extract_full_result(wait):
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
            if result.get("TOTAL") != "REP":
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
