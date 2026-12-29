# Web Security Assessment Tool

A Python-based cybersecurity project that analyzes HTTP security headers, evaluates security configurations, checks SSL/TLS certificates, and generates automated security reports.

## Features

- **HTTP Security Header Analysis:** Checks five important security headers.
- **Security Score:** Calculates a security score based on present headers.
- **Security Recommendations:** Provides recommendations for missing security headers.
- **SSL/TLS Certificate Analysis:** Checks certificate validity, issuer, expiration date, and remaining validity period.
- **JSON Reporting:** Saves analysis results in JSON format.
- **HTML Reporting:** Generates a readable HTML security assessment report.

## Technologies Used

- Python
- urllib
- JSON
- SSL
- Socket
- Certifi
- HTML
- CSS

## Security Headers Checked

- Content-Security-Policy
- Strict-Transport-Security
- X-Content-Type-Options
- X-Frame-Options
- Referrer-Policy

## Project Structure

```text
Web-Security-Assessment-Tool/
│
├── main.py
├── security_analyzer.py
├── html_report.py
├── test_server.py
├── README.md
├── .gitignore
├── security_report.json
└── security_report.html
```

## Installation

Install the required Python package:

```bash
python -m pip install certifi
```

## How to Run

First, start the local test server:

```bash
python test_server.py
```

Then, open another terminal and run:

```bash
python main.py
```

The tool analyzes the local test pages and checks the SSL/TLS certificate of the configured hostname.

## Reports

The project generates two reports:

- `security_report.json`
- `security_report.html`

## Disclaimer

This project is developed for educational purposes. Only analyze systems and websites that you own or have explicit permission to test.

## Author

Computer Engineering Student | Cybersecurity Enthusiast