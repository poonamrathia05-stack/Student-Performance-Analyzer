# Student Performance Analyzer

A Python command-line project that analyzes student marks using Pandas. It calculates totals, percentages, grades, pass status, subject averages, and exports a report.

## Features
- View student results and grades.
- Find the top performer.
- Calculate subject-wise class averages.
- Search students by name or ID.
- Display class statistics.
- Export analysis to `reports/performance_report.csv`.
- Validate missing values, duplicate IDs, and marks outside 0–100.

## Requirements
- Python 3.9 or later
- Pandas

## Run in VS Code
```bash
pip install -r requirements.txt
python main.py
```

## Folder Structure
```text
Student_Performance_Analyzer/
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── students.csv
└── reports/
```

## Input Data
Edit `data/students.csv` to add your own records. Keep these exact column names:
`Student_ID, Name, Math, Science, English, Computer, Social Studies`

Marks must be between 0 and 100, and each student ID must be unique. Sample data is created automatically if the CSV file is missing.

## Grading Scale
| Percentage | Grade |
|---|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| 40–49.99 | E |
| Below 40 | F |

A student passes when they score at least 33 in every subject. These are example rules; change them if your institution uses a different grading policy.

## Concepts Used
Python functions, Pandas DataFrames, CSV file handling, conditional statements, data validation, and calculations.

## Author
Add your name here.
