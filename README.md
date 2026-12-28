Linux Security Log Analyzer

A Python-based Linux security monitoring tool that analyzes authentication and system logs to identify suspicious SSH login activity and potentially dangerous sudo commands.

Features
SSH authentication monitoring
Successful and failed login tracking
Source IP address analysis
Detection of repeated failed SSH login attempts
Suspicious sudo command detection
Severity classification (HIGH / MEDIUM)
Automated security report generation
Support for Linux authentication log formats
Project Structure
text
python-log-analyzer/
├── detection/
│   ├── __init__.py
│   ├── suspicious_login.py
│   ├── suspicious_sudo.py
│   ├── test_detection.py
│   └── test_sudo.py
├── reports/
│   └── analysis_report.txt
├── sample_logs/
│   └── sample.log
├── screenshots/
│   ├── main-report.png
│   ├── ssh-detection.png
│   └── sudo-detection.png
├── log_analyzer.py
├── requirements.txt
├── .gitignore
└── README.md
Technologies Used
Python 3
Regular Expressions
Linux Authentication Logs
SSH
Git and GitHub
How to Run

Clone the repository:

bash
git clone YOUR_GITHUB_REPOSITORY_URL


Navigate into the project:

bash
cd python-log-analyzer


Run the analyzer:

bash
python3 log_analyzer.py sample_logs/sample.log
Screenshots
Main Security Report

!Main Security Report

SSH Attack Detection

!SSH Detection

Suspicious Sudo Command Detection

!Sudo Detection

Example Detection Results

The sample log demonstrates:

Successful and failed SSH authentication attempts.
Repeated failed login detection.
Suspicious sudo commands such as disabling UFW.
Severity-based security alerts.
Disclaimer

This project is intended for educational purposes and defensive Linux security monitoring. Sample logs are used for demonstration.

Author

Aashish