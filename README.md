# 🎓 MDU Result Automation System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.14.3-blue?style=for-the-badge&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4.41.0-green?style=for-the-badge&logo=selenium&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-3.0.2-150458?style=for-the-badge&logo=pandas&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-5.2.2-orange?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![License](https://img.shields.io/badge/License-Educational-red?style=for-the-badge)

**Automated batch result fetching from the MDU result portal — no manual data entry, no copy-paste errors.**

_MCA Project — DPG Degree College, Gurugram | Affiliated to Maharshi Dayanand University, Rohtak_

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Problem It Solves](#-problem-it-solves)
- [Features](#-features)
- [Screenshots](#-screenshots)
- [Project Structure](#-project-structure)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Usage](#-usage)
- [Input / Output Format](#-input--output-format)
- [Subject Categorisation Logic](#-subject-categorisation-logic)
- [Configuration](#-configuration)
- [Technologies Used](#-technologies-used)
- [Author](#-author)

---

## 📖 Overview

The **MDU Result Automation System** is a desktop application that automates the process of collecting semester examination results for an entire class from the Maharshi Dayanand University (MDU) online result portal.

Instead of manually entering each student's Roll Number and Registration Number into the portal and copying marks one by one — a process that takes **2–4 hours** for a class of 60 students — this tool does it all automatically in **6–10 minutes**, with zero manual data entry and zero transcription errors.

---

## 🎯 Problem It Solves

Faculty members and class representatives at MDU-affiliated colleges face a recurring problem every semester:

- The MDU result portal requires entering **Roll Number + Registration Number** individually for each student
- Marks must be manually copied from the portal into an Excel sheet
- For a class of 50–100 students this takes **hours** of repetitive work
- Manual entry introduces **transcription errors** that are hard to detect

This system **completely eliminates** that workflow by automating every step from credential entry to Excel output generation.

---

## ✨ Features

- **🤖 Full Browser Automation** — Selenium WebDriver navigates the MDU portal, fills forms, and retrieves results for each student automatically
- **📊 Batch Processing** — Process an entire class list (50–100+ students) in a single unattended run
- **📝 Smart Extraction** — Extracts Candidate Name, Father's Name, subject-wise marks, Minor marks, MDC marks, Total, and Result Status
- **⚠️ Fail / REP Detection** — Detects failed subject entries (e.g. `026F F`) and preserves them exactly as-is in the output
- **🗂️ Subject Categorisation** — Automatically routes `MI01` suffix papers → `MINOR` column and `MD01` suffix papers → `MDC` column
- **📈 Real-time Progress** — Live progress bar, percentage counter, and colour-coded log panel in the GUI
- **🛡️ Robust Error Handling** — Handles portal timeouts, slow loading, missing results, and invalid records gracefully without crashing
- **🎨 Modern Dark GUI** — Built with CustomTkinter — clean dark-theme desktop interface with status badge and footer statistics
- **💾 Excel Output** — Generates a structured `.xlsx` output file ready for academic use immediately after processing

---

## 📸 Screenshots

### Idle State — Ready to Start

![GUI Idle State](gui/assets/screenshots/idle.png)

### Running State — Scraping in Progress

![GUI Running State](gui/assets/screenshots/running.png)

> **Status badge** turns green `● running` · **Button** turns amber `⏳ Working...` · **Logs** update in real time

---

## 📁 Project Structure

```
MDU-Result-Automation-System/
│
├── main.py                         # Application entry point — launches GUI
│
├── gui/
│   ├── gui.py                      # CustomTkinter GUI (dark theme)
│   └── assets/
│       ├── logo.png
│       ├── icon.ico
│       └── screenshots/
│
├── core/
│   ├── scraper.py                  # Main Selenium automation loop
│   │                               # → calls process_results(input, output, log_cb, progress_cb)
│   ├── extractor.py                # HTML parsing, marks extraction, fail detection
│   │                               # → categorises MI01 → MINOR, MD01 → MDC
│   ├── excel_handler.py            # Pandas (read) + OpenPyXL (write) Excel operations
│   ├── browser_utils.py            # WebDriverWait helpers, retry logic, safe clicks
│   └── config.py                   # MDU portal URL, ChromeDriver path, timeouts
│
├── data/
│   ├── input/
│   │   └── Student_Lists.xlsx      # Input file — fill ROLL NO and REG. NO. columns
│   ├── output/
│   │   └── Updated_Result.xlsx     # Generated output file — all marks auto-filled
│   └── logs/
│       ├── failed_students.txt
│       ├── extraction_errors.txt
│       └── run_history.txt
│
├── chromedriver-win64/
│   └── chromedriver.exe            # Chrome WebDriver binary (must match Chrome version)
│
├── tests/
│   ├── test_extractor.py
│   └── test_excel_handler.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Prerequisites

Before running the application, ensure you have the following installed:

| Requirement   | Version              | Notes                             |
| ------------- | -------------------- | --------------------------------- |
| Python        | 3.10+                | Tested on 3.14.3                  |
| Google Chrome | Any recent           | Tested on v148.0.7778.179         |
| ChromeDriver  | Match Chrome version | Included in `chromedriver-win64/` |
| Windows OS    | Windows 10/11        | Desktop application               |

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/mrnikhilsingh/MDU-Result-Automation-System.git
cd MDU-Result-Automation-System
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

The `requirements.txt` includes:

```
selenium==4.41.0
pandas==3.0.2
openpyxl==3.1.5
customtkinter==5.2.2
```

### 3. Verify ChromeDriver

Open `core/config.py` and confirm the `CHROMEDRIVER_PATH` points to the correct location:

```python
CHROMEDRIVER_PATH = "chromedriver-win64/chromedriver.exe"
```

If your Chrome version differs from the bundled driver, download the matching ChromeDriver from:
https://developer.chrome.com/docs/chromedriver/downloads

---

## 🖥️ Usage

### Step 1 — Prepare Input File

Open `data/input/Student_Lists.xlsx` and fill in the **ROLL NO** and **REG. NO.** columns for each student. Leave all other columns empty — the system will fill them automatically.

### Step 2 — Launch the Application

```bash
python main.py
```

### Step 3 — Select Files

- Click **Browse** → select your input Excel file
- The output path is auto-suggested as `<input_name>_Updated.xlsx`
- Use **Save As** to change the output location if needed

### Step 4 — Start Processing

- Click **▶ Start Scraping**
- Monitor progress through the progress bar, percentage counter, and log panel
- The button turns amber `⏳ Working...` during processing — do not click again

### Step 5 — Collect Output

- On completion, a success dialog appears
- Open the output Excel file — all student records are fully populated

---

## 📊 Input / Output Format

### Input Excel File Structure

| Column             | Status         | Description                      |
| ------------------ | -------------- | -------------------------------- |
| `ROLL NO`          | **User fills** | Student's MDU roll number        |
| `REG. NO.`         | **User fills** | Student's registration number    |
| `CANDIDATE'S NAME` | Auto-filled    | Extracted from portal            |
| `FATHER'S NAME`    | Auto-filled    | Extracted from portal            |
| `23BCA402DS01`     | Auto-filled    | Subject marks                    |
| `23BCA402DS02`     | Auto-filled    | Subject marks                    |
| `23ENGX01AE01`     | Auto-filled    | English subject marks            |
| `23EVSX01VA01`     | Auto-filled    | EVS subject marks                |
| `24CSC402SE01`     | Auto-filled    | CSC subject marks                |
| `MINOR`            | Auto-filled    | Marks from MI01 suffix paper     |
| `MDC`              | Auto-filled    | Marks from MD01 suffix paper     |
| `TOTAL`            | Auto-filled    | Total marks or `REP` if reappear |

### Sample Output (After Processing)

| ROLL NO | CANDIDATE'S NAME | FATHER'S NAME        | DS01 | DS02 | MINOR | MDC | TOTAL |
| ------- | ---------------- | -------------------- | ---- | ---- | ----- | --- | ----- |
| 1064958 | MONISH           | RAJIV KUMAR          | 57   | 70   | 58    | 53  | 380   |
| 1064959 | MRITYUNJAY KUMAR | HARINARAYAN          | 51   | 77   | 94    | 52  | 419   |
| 1064961 | MUKUL PANWAR     | KULBEER SINGH PANWAR | 26 F | 59   | 37    | 40  | REP   |

> **Note:** Failed subject entries like `26 F` are preserved exactly as displayed on the portal. `REP` in the TOTAL column indicates a reappear student.

---

## 🗂️ Subject Categorisation Logic

The system automatically categorises subjects based on the **suffix of each paper code**:

| Paper Code Suffix | Mapped To               | Example        |
| ----------------- | ----------------------- | -------------- |
| `MI01`            | `MINOR` column          | `23BCA402MI01` |
| `MD01`            | `MDC` column            | `23MDC402MD01` |
| Others            | Matching subject column | `23BCA402DS01` |

This means no manual configuration is needed for MINOR and MDC subjects — the system identifies them automatically.

---

## 🔧 Configuration

Edit `core/config.py` to customise system behaviour:

```python
# MDU Result Portal URL
PORTAL_URL = "https://mduresults.net/"

# ChromeDriver path
CHROMEDRIVER_PATH = "chromedriver-win64/chromedriver.exe"

# Page load timeout (seconds)
PAGE_TIMEOUT = 15

# Maximum retry attempts per student
MAX_RETRIES = 3

# Default input/output paths
DEFAULT_INPUT  = "data/input/Student_Lists.xlsx"
DEFAULT_OUTPUT = "data/output/Updated_Result.xlsx"
```

---

## 🛠️ Technologies Used

| Technology         | Version        | Purpose                                |
| ------------------ | -------------- | -------------------------------------- |
| Python             | 3.14.3         | Core programming language              |
| Selenium WebDriver | 4.41.0         | Browser automation and web scraping    |
| Pandas             | 3.0.2          | Reading input Excel file               |
| OpenPyXL           | 3.1.5          | Writing output Excel file              |
| CustomTkinter      | 5.2.2          | Modern dark-theme desktop GUI          |
| ChromeDriver       | v148           | Chrome browser interface for Selenium  |
| Google Chrome      | 148.0.7778.179 | Automated browser                      |
| tkinter            | Built-in       | Base Text widget for colour-coded logs |

---

## 👤 Author

**Nikhil Singh**

- 🎓 MCA Student — DPG College, Gurugram
- 🏫 Affiliated to Maharshi Dayanand University, Rohtak
- 📅 Batch: 2025–2027
- 🔗 GitHub: [@mrnikhilsingh](https://github.com/mrnikhilsingh)
- 📁 Repository: [MDU-Result-Automation-System](https://github.com/mrnikhilsingh/MDU-Result-Automation-System)

---

## 📄 License

This project was developed for educational purposes as part of the MCA curriculum at DPG College, Gurugram (Affiliated to MDU, Rohtak). It is intended for academic use only.

---

<div align="center">

_If this project helped you, consider giving it a ⭐ on GitHub!_

</div>
