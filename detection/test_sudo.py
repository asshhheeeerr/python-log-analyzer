
from suspicious_sudo import detect_suspicious_sudo


sample_logs = [
    "2026-12-29T10:00:00+00:00 server sudo: aashish : COMMAND=/usr/sbin/ufw disable",
    "2026-12-29T10:01:00+00:00 server sudo: aashish : COMMAND=/usr/sbin/useradd testuser",
    "2026-12-29T10:02:00+00:00 server sudo: aashish : COMMAND=/usr/bin/systemctl stop ssh",
    "2026-12-29T10:03:00+00:00 server sudo: aashish : COMMAND=/usr/bin/apt update",
]

alerts = detect_suspicious_sudo(sample_logs)

print("\n===== SUDO DETECTION TEST =====")

for alert in alerts:
    print("\nALERT:", alert["alert"])
    print("Command:", alert["command"])
    print("Severity:", alert["severity"])

print("\nTotal suspicious commands detected:", len(alerts))
