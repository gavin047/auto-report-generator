# Automated Report Generator

A flexible, modular Python project to generate professional PDF reports from any type of data.

---

## Project Overview

This project can generate reports for **any domain** (Sales, Finance, HR, Marketing, etc.) using CSV, Excel, or JSON files.

---

## Project Structure

```bash
automated-report-generator/
├── main.py
├── config.py
├── requirements.txt
├── README.md
├── .env
├── data/
│   └── sample_sales.csv
├── outputs/
│   └── reports/
├── templates/
└── utils/
    ├── __init__.py
    ├── data_processor.py
    ├── report_generator.py
    └── visualizer.py
Setup Environment
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install pandas openpyxl matplotlib seaborn plotly kaleido jinja2 weasyprint python-dotenv

How to Run
python main.py

Current Features

Supports CSV, Excel, JSON
Auto file detection
Professional PDF output
Modular design

