# config.py
# URLs, timeouts, configurations

# ─────────────────────────────────────────────
#  APP METADATA
# ─────────────────────────────────────────────
APP_NAME = "Automated University Result Fetching System"
APP_VERSION = "v1.0.0"
APP_AUTHOR = "Nikhil Singh"
APP_DESCRIPTION = "MDU Portal Result Scraper using Selenium + Pandas"
CREATED_DATE = "2026-05-14"

# File paths
EXCEL_FILE = "data/input/Student_Lists.xlsx"
OUTPUT_FILE = "data/output/Updated_Result.xlsx"

# URLs
URL = "https://result.mdu.ac.in/postexam/result.aspx"

# Timeouts
SELENIUM_TIMEOUT = 10

# Other configurations
MAX_RETRIES = 3
