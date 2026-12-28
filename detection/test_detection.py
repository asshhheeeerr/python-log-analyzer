
from suspicious_login import detect_suspicious_logins


sample_logs = [
    "2026-12-29T10:00:00+00:00 server sshd: Failed password for aashish from 192.168.64.10 port 5001 ssh2",
    "2026-12-29T10:00:30+00:00 server sshd: Failed password for aashish from 192.168.64.10 port 5002 ssh2",
    "2026-12-29T10:01:00+00:00 server sshd: Failed password for aashish from 192.168.64.10 port 5003 ssh2",
    "2026-12-29T10:01:30+00:00 server sshd: Failed password for aashish from 192.168.64.10 port 5004 ssh2",
    "2026-12-29T10:02:00+00:00 server sshd: Failed password for aashish from 192.168.64.10 port 5005 ssh2",
]

alerts = detect_suspicious_logins(sample_logs)

print("\n===== TIME-BASED DETECTION TEST =====")

if alerts:

    for alert in alerts:
        print("ALERT:", alert["alert"])
        print("IP:", alert["ip"])
        print("Failed attempts:", alert["failed_attempts"])
        print("Severity:", alert["severity"])

else:
    print("No suspicious activity detected.")
