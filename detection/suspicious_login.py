
from collections import defaultdict
from datetime import datetime, timedelta
import re


def parse_timestamp(log):

    # Ubuntu ISO timestamp
    iso_match = re.match(
        r"^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:[+-]\d{2}:\d{2}|Z))",
        log
    )

    if iso_match:
        try:
            return datetime.fromisoformat(
                iso_match.group(1).replace("Z", "+00:00")
            )
        except ValueError:
            return None

    # Traditional Linux syslog timestamp
    syslog_match = re.match(
        r"^([A-Z][a-z]{2}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2})",
        log
    )

    if syslog_match:
        try:
            current_year = datetime.now().year

            return datetime.strptime(
                f"{current_year} {syslog_match.group(1)}",
                "%Y %b %d %H:%M:%S"
            )

        except ValueError:
            return None

    return None


def detect_suspicious_logins(logs, threshold=5, window_minutes=5):

    failed_attempts = defaultdict(list)

    for log in logs:

        if "Failed password" not in log:
            continue

        ip_match = re.search(r"from ([0-9a-fA-F:.]+)", log)

        timestamp = parse_timestamp(log)

        if not ip_match or not timestamp:
            continue

        ip_address = ip_match.group(1)

        failed_attempts[ip_address].append(timestamp)

    suspicious_ips = []

    window = timedelta(minutes=window_minutes)

    for ip, timestamps in failed_attempts.items():

        timestamps.sort()

        left = 0

        for right in range(len(timestamps)):

            while timestamps[right] - timestamps[left] > window:
                left += 1

            count = right - left + 1

            if count >= threshold:

                severity = "HIGH" if count >= 10 else "MEDIUM"

                suspicious_ips.append({
                    "ip": ip,
                    "failed_attempts": count,
                    "severity": severity,
                    "alert": "Repeated failed SSH attempts within time window"
                })

                break

    return suspicious_ips
