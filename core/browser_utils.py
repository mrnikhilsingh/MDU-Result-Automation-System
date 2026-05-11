# browser_utils.py
# Selenium waits & safe clicks

import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def safe_click(wait, by, value, retries=3):
    for i in range(retries):
        try:
            wait.until(EC.element_to_be_clickable((by, value))).click()
            return True
        except:
            time.sleep(2)
    return False
