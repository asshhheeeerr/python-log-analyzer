
import sys
import re
from datetime import datetime
from collections import Counter

from detection.suspicious_login import detect_suspicious_logins
from detection.suspicious_sudo import detect_suspicious_sudo


def analyze_logs(file_name):

    with open(file_name, "r", encoding="utf-8", errors="replace") as file:
        logs = file.readlines()

    total_logs = len(logs)

    successful_logins = 0
    failed_logins = 0
    sudo_events = 0

    failed_details = []
    sudo_details = []

    failed_ips = Counter()
    successful_ips = Counter()

    # Analyse log entries
    for log in logs:

        log = log.strip()

        # Successful SSH logins
        if "Accepted password" in log or "Accepted publickey" in log:

            successful_logins += 1

            match = re.search(r"from ([0-9a-fA-F:.]+)", log)

            if match:
                successful_ips[match.group(1)] += 1

        # Failed SSH logins
        if "Failed password" in log:

            failed_logins += 1
            failed_details.append(log)

            match = re.search(r"from ([0-9a-fA-F:.]+)", log)

            if match:
                failed_ips[match.group(1)] += 1

        # Sudo activity
        if "sudo:" in log and "COMMAND=" in log:

            sudo_events += 1
            sudo_details.append(log)

    # Run detection modules
    suspicious_ips = detect_suspicious_logins(logs)
    suspicious_sudo = detect_suspicious_sudo(logs)

    # Display report
    print("\n===== LINUX SECURITY MONITOR =====")

    print("Generated:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("Source file:", file_name)
    print("Total log entries:", total_logs)

    print("\n===== SSH AUTHENTICATION =====")
    print("Successful logins:", successful_logins)
    print("Failed logins:", failed_logins)

    print("\n===== SUDO ACTIVITY =====")
    print("Sudo commands executed:", sudo_events)

    print("\n===== SUCCESSFUL LOGIN IPs =====")

    for ip, count in successful_ips.items():
        print(f"{ip}: {count}")

    print("\n===== FAILED LOGIN IPs =====")

    for ip, count in failed_ips.items():
        print(f"{ip}: {count}")

    # SSH alerts
    print("\n===== SSH SECURITY ALERTS =====")

    if suspicious_ips:

        for alert in suspicious_ips:

            print("\nWARNING:", alert["alert"])
            print("Source IP:", alert["ip"])
            print("Failed attempts:", alert["failed_attempts"])
            print("Severity:", alert["severity"])

    else:
        print("No repeated failed SSH login patterns detected.")

    # Sudo alerts
    print("\n===== SUDO SECURITY ALERTS =====")

    if suspicious_sudo:

        for alert in suspicious_sudo:

            print("\nWARNING:", alert["alert"])
            print("Command:", alert["command"])
            print("Severity:", alert["severity"])
            print("Details:", alert["details"])

    else:
        print("No suspicious sudo commands detected.")

    # Generate report
    with open("analysis_report.txt", "w", encoding="utf-8") as report:

        report.write("===== LINUX SECURITY ANALYSIS REPORT =====\n")

        report.write(
            f"Generated: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n"
        )

        report.write(f"Source file: {file_name}\n")
        report.write(f"Total log entries: {total_logs}\n")

        report.write("\n===== SSH AUTHENTICATION =====\n")
        report.write(f"Successful logins: {successful_logins}\n")
        report.write(f"Failed logins: {failed_logins}\n")

        report.write("\n===== SUDO ACTIVITY =====\n")
        report.write(f"Sudo commands executed: {sudo_events}\n")

        report.write("\n===== SUCCESSFUL LOGIN IPs =====\n")

        for ip, count in successful_ips.items():
            report.write(f"{ip}: {count}\n")

        report.write("\n===== FAILED LOGIN IPs =====\n")

        for ip, count in failed_ips.items():
            report.write(f"{ip}: {count}\n")

        report.write("\n===== SSH SECURITY ALERTS =====\n")

        if suspicious_ips:

            for alert in suspicious_ips:

                report.write(f"\nWARNING: {alert['alert']}\n")
                report.write(f"Source IP: {alert['ip']}\n")
                report.write(f"Failed attempts: {alert['failed_attempts']}\n")
                report.write(f"Severity: {alert['severity']}\n")

        else:
            report.write("No repeated failed SSH login patterns detected.\n")

        report.write("\n===== SUDO SECURITY ALERTS =====\n")

        if suspicious_sudo:

            for alert in suspicious_sudo:

                report.write(f"\nWARNING: {alert['alert']}\n")
                report.write(f"Command: {alert['command']}\n")
                report.write(f"Severity: {alert['severity']}\n")
                report.write(f"Details: {alert['details']}\n")

        else:
            report.write("No suspicious sudo commands detected.\n")

        report.write("\n===== FAILED LOGIN DETAILS =====\n")

        for entry in failed_details:
            report.write(entry + "\n")

        report.write("\n===== SUDO COMMAND DETAILS =====\n")

        for entry in sudo_details:
            report.write(entry + "\n")

    print("\nReport saved successfully!")
    print("Output file: analysis_report.txt")


if __name__ == "__main__":

    if len(sys.argv) > 2:
        print("Usage: python3 log_analyzer.py [filename]")
        sys.exit(1)

    file_name = sys.argv[1] if len(sys.argv) == 2 else "ubuntu_auth.log"

    try:
        analyze_logs(file_name)

    except FileNotFoundError:
        print("Error: Log file not found!")

    except PermissionError:
        print("Error: Permission denied!")
