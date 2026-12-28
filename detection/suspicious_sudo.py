
SUSPICIOUS_COMMANDS = [
    "useradd",
    "userdel",
    "usermod",
    "passwd",
    "iptables",
    "ufw disable",
    "systemctl stop ssh",
    "systemctl disable ssh",
    "systemctl stop fail2ban",
    "chmod 777",
    "sshd_config",
]


def detect_suspicious_sudo(logs):

    alerts = []

    for log in logs:

        if "sudo:" not in log or "COMMAND=" not in log:
            continue

        for command in SUSPICIOUS_COMMANDS:

            if command in log:

                alerts.append({
                    "command": command,
                    "details": log.strip(),
                    "severity": "HIGH",
                    "alert": "Potentially sensitive sudo command detected"
                })

                break

    return alerts
