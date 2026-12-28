import unittest
from suspicious_sudo import detect_suspicious_sudo


class TestSuspiciousSudo(unittest.TestCase):

    def setUp(self):
        self.sample_logs = [
            "2026-12-29T10:00:00+00:00 server sudo: aashish : COMMAND=/usr/sbin/ufw disable",
            "2026-12-29T10:01:00+00:00 server sudo: aashish : COMMAND=/usr/sbin/useradd testuser",
            "2026-12-29T10:02:00+00:00 server sudo: aashish : COMMAND=/usr/bin/systemctl stop ssh",
            "2026-12-29T10:03:00+00:00 server sudo: aashish : COMMAND=/usr/bin/apt update",
        ]

    def test_detects_suspicious_commands(self):
        alerts = detect_suspicious_sudo(self.sample_logs)

        self.assertEqual(len(alerts), 3)

    def test_detects_firewall_disable(self):
        alerts = detect_suspicious_sudo(self.sample_logs)

        commands = [alert["command"] for alert in alerts]

        self.assertIn("ufw disable", commands)

    def test_detects_user_creation(self):
        alerts = detect_suspicious_sudo(self.sample_logs)

        commands = [alert["command"] for alert in alerts]

        self.assertIn("useradd", commands)

    def test_detects_ssh_service_stop(self):
        alerts = detect_suspicious_sudo(self.sample_logs)

        commands = [alert["command"] for alert in alerts]

        self.assertIn("systemctl stop ssh", commands)

    def test_ignores_normal_apt_update(self):
        alerts = detect_suspicious_sudo(self.sample_logs)

        commands = [alert["command"] for alert in alerts]

        self.assertNotIn("apt update", commands)


if __name__ == "__main__":
    unittest.main()