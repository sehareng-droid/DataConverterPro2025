# DataConverterPro – Python File Automation Tool

## Overview
DataConverterPro is a Python-based automation tool that converts multiple types of input files (CSV, Excel, TXT) into different output formats: CSV, JSON, SQL (SQLite), or PDF. It efficiently handles **batch conversion** of files grouped by original format and automatically logs all conversions and errors.

---

## Key Features
- Detects and groups input files by original format
- Prompts the user **once per group** for the desired output format
- Converts all files in the group to the selected format
- Supports CSV, Excel, TXT inputs
- Exports to CSV, JSON, SQL (SQLite), and PDF
- Generates professional PDF tables with proper formatting
- Automatically creates `log.txt` to record conversions and errors

---

## Technologies Used
- Python 3.x  
- Pandas  
- SQLAlchemy (for SQLite export)  
- ReportLab (for PDF generation)  
- JSON library  

---

## How to Use
1. Place your input files in the `Input/` folder.
2. Run the script:

```bash
python main1.py
