# Changelog

All notable changes to this project will be documented in this file.

The format is based on Keep a Changelog and this project follows Semantic Versioning.

---

## [1.1.0] - 2026-05-21

### Added

- Migrated GUI from Tkinter to CustomTkinter.
- Added PNG-based asset system for GUI icons.
- Added graduation cap logo in application header.
- Added icon support for action buttons.
- Added loading indicator while scraping is in progress.
- Added dynamic application title from configuration.
- Added modern themed UI with improved visual consistency.

### Improved

- Redesigned GUI layout using CustomTkinter components.
- Improved progress section styling.
- Improved log panel appearance and readability.
- Enhanced frame styling with rounded corners.
- Improved user feedback during long-running scraping operations.
- Better button state management during scraping.

### Fixed

- Fixed loading state restoration after scraping completion.
- Fixed CustomTkinter widget configuration issues.
- Fixed inconsistent styling across GUI components.

---

## [1.0.0] - 2026-05-11

### Added

- Complete automated university result fetching workflow.
- Modular project architecture.
- Tkinter-based desktop GUI.
- Excel file upload and output generation.
- Student-wise automated result processing.
- Automatic extraction of:
  - Candidate Name
  - Father Name
  - Subject-wise Marks
  - Total Marks
- Minor subject categorization.
- MDC subject categorization.
- REP/Fail detection.
- Dynamic subject-to-column mapping.
- Progress tracking support.
- Logging support.

### Improved

- Refactored scraper into multiple modules:
  - scraper.py
  - extractor.py
  - excel_handler.py
  - browser_utils.py
  - config.py
- Organized project structure into:
  - core
  - gui
  - data
  - tests
  - analytics
  - reports

### Fixed

- Fixed Excel header mapping issues.
- Fixed NaN handling in roll number and registration number fields.
- Fixed extraction failures caused by dynamic page loading.
- Fixed subject extraction for failed students.
- Fixed handling of missing total marks rows.
- Fixed Minor/MDC subject mapping.

---

## [0.1.0] - 2026-05-02

### Added

- Initial stable scraper implementation.
- Selenium-based website automation.
- Roll number and registration number based result lookup.
- Result page navigation automation.
- Subject-wise marks extraction.
- Excel integration using OpenPyXL.
- Retry-based safe click mechanism.
- Explicit wait support using WebDriverWait.

### Improved

- Improved extraction reliability.
- Improved browser interaction stability.
- Improved handling of slow network conditions.

### Fixed

- Fixed element-not-found issues caused by delayed page loading.
- Fixed extraction reliability for dynamic content.

---

## [0.0.2] - 2026-04-26

### Added

- Enhanced result extraction logic.
- Improved exception handling.
- Additional ignore rules in .gitignore.

### Fixed

- Multiple extraction edge cases.
- Improved scraper stability.

---

## [0.0.1] - 2026-04-06

### Added

- Initial project setup.
- Selenium web scraper.
- Requirements file.
- Basic result fetching prototype.
- Initial Excel processing workflow.
