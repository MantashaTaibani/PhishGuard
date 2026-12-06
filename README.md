
# PhishGuard - Email Phishing Detection System

PhishGuard is a beginner-friendly, terminal-based cybersecurity project developed using Python on Ubuntu Linux.

It analyzes email content to identify suspicious phrases, potentially unsafe URLs, and other phishing indicators. It assigns a risk level based on the detected indicators and generates an analysis report.

## Features

- Suspicious keyword detection
- URL detection and analysis
- Detection of URLs containing IP addresses
- HTTP URL warnings
- Risk scoring system
- LOW, MEDIUM, and HIGH risk classification
- Automatic report generation
- Previous report viewer

## Technologies Used

- Python 3
- Ubuntu Linux
- Regular Expressions
- Linux Terminal
- Git and GitHub

## Project Structure

PhishGuard/
│
├── main.py
├── detector.py
├── view_reports.py
├── README.md
├── reports/
└── sample/

## Installation

### 1. Clone the Repository

Open your Ubuntu terminal and run:

```bash
git clone https://github.com/MantashaTaibani/PhishGuard.git
```

### 2. Navigate to the Project Directory

```bash
cd PhishGuard
```

### 3. Run PhishGuard

No additional dependencies are required. Run the following command to start the program:

```bash
python3 main.py
```

### 4. View Previous Reports

To view previously generated analysis reports, run:

```bash
python3 view_reports.py
```

## Usage

Run the email detection program:

python3 main.py

View previous reports:

python3 view_reports.py

## How It Works

1. The user enters email content.
2. PhishGuard checks for suspicious phrases.
3. It analyzes URLs for warning signs.
4. A risk score is calculated.
5. A risk level is displayed.
6. An analysis report is saved in the reports directory.

## Disclaimer

PhishGuard is an educational, rule-based detection tool.

It does not guarantee that an email is safe or malicious. Its results should be treated as indicators for further investigation.



By:
Mantasha Taibani

Diploma IT Student | Cybersecurity Learner
