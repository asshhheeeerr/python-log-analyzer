<h1 align="center">🐍 Python Linux Security Log Analyzer</h1>

<h3 align="center">Automated Linux Authentication Monitoring & Suspicious Activity Detection</h3>

<p align="center">
 <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
 <img src="https://img.shields.io/badge/Linux-Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white" alt="Linux">
 <img src="https://img.shields.io/badge/Security-Log%20Analysis-2EA44F?style=for-the-badge" alt="Security">
 <img src="https://img.shields.io/badge/Detection-Rule%20Based-blue?style=for-the-badge" alt="Detection">
 <img src="https://img.shields.io/badge/Status-Active-success?style=for-the-badge" alt="Project Status">
</p>

<p align="center">
 <b>A Python-based security monitoring tool that analyzes Linux authentication logs, detects suspicious SSH login activity, identifies potentially dangerous sudo commands, and generates security reports.</b>
</p>

<p align="center">
 <a href="#about">About</a> •
 <a href="#objectives">Objectives</a> •
 <a href="#features">Features</a> •
 <a href="#architecture">Architecture</a> •
 <a href="#installation">Installation</a> •
 <a href="#usage">Usage</a> •
 <a href="#detection">Detection</a> •
 <a href="#screenshots">Screenshots</a>
</p>

<hr>

<h2 id="about">📖 About This Project</h2>

<p>Welcome to the <b>Python Linux Security Log Analyzer!</b></p>

<p>
This project demonstrates practical Linux security monitoring and Python-based log analysis.
</p>

<p>
The application processes Linux authentication log files and extracts useful security information to help identify potentially suspicious activities.
</p>

<p>It focuses on two important areas:</p>

<ul>
 <li>🔐 <b>SSH Authentication Monitoring:</b> Identifies successful and failed SSH login attempts and detects repeated failed authentication patterns.</li>
 <li>🛡️ <b>Sudo Activity Monitoring:</b> Identifies potentially sensitive administrative commands that could affect system security.</li>
</ul>

<p>
The analyzer generates structured security reports containing authentication statistics, suspicious activity alerts, and relevant findings.
</p>

<p>
This project was developed as a hands-on learning experience in Python programming, Linux administration, cybersecurity fundamentals, and security log analysis.
</p>

<hr>

<h2 id="objectives">🎯 Project Objectives</h2>

<p>Through this project, the main learning objectives are:</p>

<ul>
 <li>Understand Linux authentication logs.</li>
 <li>Learn how SSH authentication events are recorded.</li>
 <li>Analyze successful and failed login attempts.</li>
 <li>Identify repeated failed SSH authentication patterns.</li>
 <li>Monitor privileged sudo commands.</li>
 <li>Detect potentially sensitive administrative activity.</li>
 <li>Use Python regular expressions for log parsing.</li>
 <li>Apply Python collections for event aggregation.</li>
 <li>Generate automated security reports.</li>
 <li>Understand basic security monitoring and alerting concepts.</li>
</ul>

<hr>

<h2 id="features">⚡ Features</h2>

<h3>🔐 SSH Authentication Analysis</h3>

<ul>
 <li>Counts successful SSH logins.</li>
 <li>Counts failed SSH authentication attempts.</li>
 <li>Extracts source IP addresses from authentication events.</li>
 <li>Groups authentication activity by source IP.</li>
 <li>Detects repeated failed login attempts within a configurable time window.</li>
 <li>Assigns severity levels to suspicious login patterns.</li>
</ul>

<h3>🛡️ Sudo Activity Analysis</h3>

<ul>
 <li>Identifies sudo commands executed by users.</li>
 <li>Detects potentially sensitive administrative commands.</li>
 <li>Highlights suspicious system administration activity.</li>
 <li>Provides severity classifications.</li>
 <li>Displays relevant log entries for investigation.</li>
</ul>

<h3>📊 Automated Security Reporting</h3>

<ul>
 <li>Displays total log entries processed.</li>
 <li>Provides SSH authentication statistics.</li>
 <li>Displays successful and failed login IP summaries.</li>
 <li>Reports suspicious SSH authentication patterns.</li>
 <li>Reports potentially sensitive sudo activity.</li>
 <li>Saves the generated report to a text file.</li>
</ul>

<hr>

<h2 id="architecture">🏗️ Project Architecture</h2>

<p>The project uses a modular Python structure to separate log analysis from security detection logic.</p>

<pre>
python-log-analyzer/
│
├── detection/
│ ├── __init__.py
│ ├── suspicious_login.py
│ ├── suspicious_sudo.py
│ ├── test_detection.py
│ └── test_sudo.py
│
├── sample_logs/
│ └── sample.log
│
├── screenshots/
│ ├── main-report.png
│ ├── ssh-detection.png
│ └── sudo-detection.png
│
├── log_analyzer.py
├── requirements.txt
├── README.md
└── .gitignore
</pre>

<h3>📂 File Description</h3>

<table>
<tr><th>File</th><th>Purpose</th></tr>
<tr><td><code>log_analyzer.py</code></td><td>Main application and log analysis</td></tr>
<tr><td><code>suspicious_login.py</code></td><td>SSH authentication detection</td></tr>
<tr><td><code>suspicious_sudo.py</code></td><td>Suspicious sudo command detection</td></tr>
<tr><td><code>test_detection.py</code></td><td>SSH detection tests</td></tr>
<tr><td><code>test_sudo.py</code></td><td>Sudo detection tests</td></tr>
<tr><td><code>sample.log</code></td><td>Sanitized sample authentication data</td></tr>
<tr><td><code>requirements.txt</code></td><td>Project dependencies</td></tr>
<tr><td><code>screenshots/</code></td><td>Project screenshots</td></tr>
</table>

<hr>

<h2 id="workflow">⚙️ How It Works</h2>

<p>The analyzer follows a structured process to examine Linux authentication events and generate security alerts.</p>

<ol>
 <li><b>Log Collection:</b> Receives a Linux authentication log file.</li>
 <li><b>Log Parsing:</b> Processes individual log entries.</li>
 <li><b>Event Classification:</b> Identifies SSH and sudo activity.</li>
 <li><b>Threat Detection:</b> Evaluates suspicious patterns using detection modules.</li>
 <li><b>Alert Generation:</b> Assigns severity levels to flagged events.</li>
 <li><b>Report Generation:</b> Produces a readable security report.</li>
</ol>

<hr>

<h2 id="technologies">💻 Technologies Used</h2>

<table>
<tr><th>Technology</th><th>Purpose</th></tr>
<tr><td>Python 3</td><td>Main programming language</td></tr>
<tr><td>Regular Expressions</td><td>Log parsing and pattern matching</td></tr>
<tr><td>Collections</td><td>Grouping and counting authentication events</td></tr>
<tr><td>Datetime</td><td>Timestamp processing and time-window detection</td></tr>
<tr><td>Linux / Ubuntu</td><td>Authentication log source</td></tr>
<tr><td>SSH</td><td>Authentication event monitoring</td></tr>
<tr><td>Git</td><td>Version control</td></tr>
<tr><td>GitHub</td><td>Project hosting</td></tr>
</table>

<p>The analyzer primarily uses Python's standard library, keeping the project lightweight and easy to run.</p>

<hr>

<h2 id="installation">📥 Installation & Setup</h2>

<h3>Requirements</h3>

<ul>
 <li>Python 3 installed.</li>
 <li>Git installed.</li>
 <li>macOS, Linux, or another compatible operating system.</li>
 <li>A Linux authentication log file or the included sanitized sample.</li>
</ul>

<h3>Step 01 — Clone the Repository</h3>

<pre><code>git clone https://github.com/asshhheeeerr/python-log-analyzer.git</code></pre>

<h3>Step 02 — Navigate to the Project</h3>

<pre><code>cd python-log-analyzer</code></pre>

<h3>Step 03 — Check Python</h3>

<pre><code>python3 --version</code></pre>

<h3>Step 04 — Run the Analyzer</h3>

<pre><code>python3 log_analyzer.py sample_logs/sample.log</code></pre>

<h3>Step 05 — View the Generated Report</h3>

<pre><code>cat analysis_report.txt</code></pre>

<hr>

<h2 id="usage">🚀 Usage</h2>

<p>The analyzer accepts a log file path as a command-line argument.</p>

<h3>Analyze the Included Sample Log</h3>

<pre><code>python3 log_analyzer.py sample_logs/sample.log</code></pre>

<h3>Analyze Another Authorized Log File</h3>

<pre><code>python3 log_analyzer.py /path/to/auth.log</code></pre>

<p>Replace the example path with the actual location of your authorized Linux authentication log.</p>

<h3>Run Detection Tests</h3>

<pre><code>python3 -m unittest discover -s detection -v</code></pre>

<h3>View the Generated Report</h3>

<pre><code>cat analysis_report.txt</code></pre>

<hr>

<h2 id="detection">🔍 Security Detection Capabilities</h2>

<h3>01 — Repeated Failed SSH Login Detection</h3>

<p>
The SSH detection module groups failed password authentication events by source IP address and evaluates repeated attempts within a configurable time window.
</p>

<table>
<tr><th>Detection Setting</th><th>Default</th></tr>
<tr><td>Failed Login Threshold</td><td>5 attempts</td></tr>
<tr><td>Time Window</td><td>5 minutes</td></tr>
<tr><td>Medium Severity</td><td>5–9 attempts</td></tr>
<tr><td>High Severity</td><td>10 or more attempts</td></tr>
</table>

<h3>02 — Suspicious Sudo Command Detection</h3>

<p>
The sudo detection module identifies potentially sensitive administrative operations.
</p>

<p>Examples of monitored command categories include:</p>

<ul>
 <li>Firewall configuration changes.</li>
 <li>User account management.</li>
 <li>SSH service configuration changes.</li>
 <li>Critical service shutdown operations.</li>
</ul>

<p>
These alerts identify activity requiring investigation. A flagged command is not automatically proof of malicious activity.
</p>

<h3>03 — Severity Classification</h3>

<table>
<tr><th>Severity</th><th>Meaning</th></tr>
<tr><td>HIGH</td><td>Potentially sensitive activity requiring attention.</td></tr>
<tr><td>MEDIUM</td><td>Repeated authentication activity requiring investigation.</td></tr>
</table>

<hr>

<h2 id="screenshots">📸 Screenshots & Project Demonstration</h2>

<p>The following screenshots demonstrate the analyzer's output and detection capabilities using sample log data.</p>

<h3>📊 Main Security Report</h3>

<p align="center">
 <img src="screenshots/main-report.png" width="90%" alt="Main Linux Security Analyzer Report">
</p>

<h3>🔐 SSH Authentication Detection</h3>

<p align="center">
 <img src="screenshots/ssh-detection.png" width="90%" alt="SSH Detection Output">
</p>

<h3>🛡️ Suspicious Sudo Detection</h3>

<p align="center">
 <img src="screenshots/sudo-detection.png" width="90%" alt="Sudo Detection Output">
</p>

<hr>

<h2 id="privacy">🔒 Privacy & Data Protection</h2>

<p>Privacy is an important consideration when working with authentication logs.</p>

<ul>
 <li>Original private authentication logs are excluded from the intended public repository.</li>
 <li>Real usernames and system hostnames are not displayed in this documentation.</li>
 <li>Real authentication IP addresses are not published in examples.</li>
 <li>Only sanitized sample data should be committed to the public repository.</li>
 <li>Passwords, private keys, credentials, and sensitive system information must never be uploaded.</li>
</ul>

<p>This project is intended for authorized security monitoring and educational use.</p>

<hr>

<h2 id="limitations">⚠️ Current Limitations</h2>

<ul>
 <li>Detection is rule-based rather than machine-learning-based.</li>
 <li>Analysis currently operates on supplied log files.</li>
 <li>Detection accuracy depends on the log format and available information.</li>
 <li>IP addresses alone cannot establish whether an activity is malicious.</li>
 <li>The tool does not automatically block suspicious IP addresses.</li>
 <li>Alerts require human review and investigation.</li>
</ul>

<hr>

<h2 id="future">🔮 Future Improvements</h2>

<p>Potential improvements planned for future versions:</p>

<ul>
 <li>📈 Graphical security dashboard.</li>
 <li>📄 CSV and JSON report exports.</li>
 <li>⏱️ Real-time authentication log monitoring.</li>
 <li>🌐 IP reputation and threat intelligence integration.</li>
 <li>🚨 Configurable detection thresholds.</li>
 <li>📊 Login activity visualizations.</li>
 <li>🔔 Automated security notifications.</li>
 <li>🧪 Expanded automated testing.</li>
</ul>

<hr>

<h2 id="security">🔐 Security Disclaimer</h2>

<p>This project is developed for educational purposes, authorized security monitoring, and defensive cybersecurity research.</p>

<ul>
 <li>Analyze only logs from systems you own or are authorized to monitor.</li>
 <li>Protect authentication logs because they may contain sensitive information.</li>
 <li>Review security alerts before taking action.</li>
 <li>Do not publish private system information in public repositories.</li>
</ul>

<p>This is an independent educational project and is not affiliated with or officially endorsed by Python, Ubuntu, or any Linux distribution.</p>

<hr>

<h2 id="contributions">🤝 Contributions</h2>

<p>Suggestions, bug reports, improvements, and documentation contributions are welcome.</p>

<ol>
 <li>Fork this repository.</li>
 <li>Create a new branch for your changes.</li>
 <li>Make your improvements.</li>
 <li>Commit your changes.</li>
 <li>Submit a pull request.</li>
</ol>

<hr>

<h2 id="support">⭐ Support This Project</h2>

<ul>
 <li>⭐ Star the repository.</li>
 <li>🍴 Fork the project.</li>
 <li>💻 Experiment with your own sanitized log files.</li>
 <li>🤝 Contribute improvements.</li>
</ul>

<hr>

<p align="center">
 <b>Learn Python. Analyze Linux Logs. Strengthen Security.</b>
 <br><br>
 Made with ❤️ by Aashish
</p>
