# Python Log and Cost Analyzer

A Python command-line tool for analyzing application logs and cloud billing data. It summarizes service errors and warnings, calculates team spending, identifies budget overruns, and generates CSV and JSON reports.

## Project Overview

This project was developed as part of the TS Academy Python Final Project.

It demonstrates practical Python programming skills, including file handling, CSV processing, exception handling, data analysis, modular programming, and report generation.

## Features

- Parses application log files.
- Counts ERROR and WARNING events by service.
- Detects and skips malformed log entries.
- Reads cloud billing data from CSV files.
- Calculates total spending and budgets by team.
- Identifies teams exceeding their budgets.
- Displays formatted summaries in the terminal.
- Generates reports in CSV and JSON formats.

## Project Structure

```text
log-cost-analyzer/
├── app.log
├── billing.csv
├── main.py
├── parsers.py
├── report.py
├── report.csv
├── report.json
├── requirements.txt
├── README.md
└── .gitignore
```

## Technologies Used

- Python 3
- CSV module
- JSON module
- Tabulate
- Linux/Ubuntu terminal

## Installation

Clone the repository:

```bash
git clone https://github.com/danwealth67/Ts-academy-log-cost-analyzer.git
```

Navigate into the project directory:

```bash
cd Ts-academy-log-cost-analyzer
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the analyzer with the log file and billing file as command-line arguments:

```bash
python main.py app.log billing.csv
```

## Generated Reports

The application generates two reports:

- `report.csv` — Contains service log summaries and team billing information.
- `report.json` — Contains structured log and billing analysis results.

## Sample Results

### Service Log Summary

| Service | Errors | Warnings |
|---|---:|---:|
| db | 2 | 3 |
| web | 2 | 5 |
| payments | 1 | 1 |
| auth | 1 | 2 |

Malformed log lines skipped: **2**

### Team Billing Summary

| Team | Total Cost | Total Budget | Over Budget |
|---|---:|---:|---|
| platform | 1646.15 | 2050.00 | No |
| data | 1700.80 | 1500.00 | Yes |
| analytics | 665.10 | 1000.00 | No |
| payments | 1961.05 | 1950.00 | Yes |

## Learning Outcomes

Through this project, I gained practical experience with:

- Building modular Python applications.
- Processing structured and unstructured data.
- Handling malformed input and file
