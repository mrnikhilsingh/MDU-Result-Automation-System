# Automated University Result Fetching System

A Python-based application for automating the extraction of university exam results from the MDU result portal using Selenium WebDriver and Tkinter GUI.

## Features

- Automated result scraping from MDU result portal
- Tkinter-based GUI for easy operation
- Excel file input/output support
- Progress tracking and logging
- Error handling and retry mechanisms

## Project Structure

```
result-web-scraping/
├── main.py (App entry point, runs GUI)
├── gui/
│   ├── gui.py (Tkinter interface, bars, logs)
│   └── assets/ (logo.png, icon.ico, screenshots/)
├── core/
│   ├── scraper.py (Selenium student loop & automation)
│   ├── extractor.py (Marks parsing & result logic)
│   ├── excel_handler.py (Read/write pandas & openpyxl)
│   ├── browser_utils.py (Selenium waits & safe clicks)
│   └── config.py (URLs, timeouts, configurations)
├── data/
│   ├── input/ (Student_Lists.xlsx)
│   ├── output/ (Updated_Result.xlsx)
│   └── logs/ (failed_students.txt, extraction_errors.txt, run_history.txt)
├── tests/ (test_extractor.py, test_excel_handler.py, sample_results/)
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Place your student list Excel file in `data/input/Student_Lists.xlsx`

## Usage

Run the application:

```bash
python main.py
```

1. Select input Excel file containing student roll numbers and registration numbers
2. Choose output file location
3. Click "Start Scraping" to begin the process
4. Monitor progress through the progress bar and logs

## Requirements

- Python 3.7+
- Chrome browser
- ChromeDriver (included in chromedriver-win64/)

## Dependencies

- selenium
- pandas
- openpyxl
- tkinter (built-in with Python)

## Configuration

Edit `core/config.py` to modify:

- URLs
- File paths
- Timeouts
- Retry counts

## License

This project is developed for educational purposes.
