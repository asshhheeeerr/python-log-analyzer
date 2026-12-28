
import unittest
from suspicious_login import detect_suspicious_logins


class TestSuspiciousLogins(unittest.TestCase):

    def setUp(self):
        self.sample_logs = [
            "2026-12-29T10:00:00+00:00 server sshd: Failed password for aashish from 192.168.64.10 port 5001 ssh2",
            "2026-12-29T10:00:30+00:00 server sshd: Failed password for aashish from 192.168.64.10 port 5002 ssh2",
            "2026-12-29T10:01:00+00:00 server sshd: Failed password for aashish from 192.168.64.10 port 5003 ssh2",
            "2026-12-29T10:01:30+00:00 server sshd: Failed password for aashish from 192.168.64.10 port 5004 ssh2",
            "2026-12-29T10:02:00+00:00 server sshd: Failed password for aashish from 192.168.64.10 port 5005 ssh2",
        ]

    def test_detects_repeated_failed_logins(self):
        alerts = detect_suspicious_logins(self.sample_logs)

        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["ip"], "192.168.64.10")
        self.assertEqual(alerts[0]["failed_attempts"], 5)
        self.assertEqual(alerts[0]["severity"], "MEDIUM")

    def test_no_alert_below_threshold(self):
        alerts = detect_suspicious_logins(self.sample_logs[:3])

        self.assertEqual(alerts, [])

    def test_no_alert_for_successful_login_only(self):
        logs = [
            "2026-12-29T10:00:00+00:00 server sshd: Accepted password for aashish from 192.168.64.10 port 5001 ssh2"
        ]

        alerts = detect_suspicious_logins(logs)

        self.assertEqual(alerts, [])

    def test_detects_high_severity_attempts(self):
        logs = [
            f"2026-12-29T10:00:{second:02d}+00:00 server sshd: Failed password for aashish from 192.168.64.10 port 5001 ssh2"
            for second in range(10)
        ]

        alerts = detect_suspicious_logins(
            logs,
            threshold=10,
            window_minutes=5
        )

        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["failed_attempts"], 10)
        self.assertEqual(alerts[0]["severity"], "HIGH")


if __name__ == "__main__":
    unittest.main()
