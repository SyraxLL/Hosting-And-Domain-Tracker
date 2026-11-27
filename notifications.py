import os
import re
from datetime import date

from database import init_db, list_services


def days_remaining(expires_on):
    return (date.fromisoformat(expires_on) - date.today()).days


def upcoming_services(records, days):
    return [row for row in records if 0 <= days_remaining(row["expires_on"]) < days]


def send_notifications():
    import requests

    records = upcoming_services(list_services(), 7)
    if not records:
        return "No upcoming renewals."
    topic = os.getenv("NTFY_TOPIC", "")
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", topic):
        raise ValueError("Set NTFY_TOPIC to 1-64 letters, digits, hyphens, or underscores.")
    lines = []
    for record in records:
        days = days_remaining(record["expires_on"])
        if days == 0:
            status = "due today"
        elif days == 1:
            status = "1 day left"
        else:
            status = f"{days} days left"
        lines.append(f"{record['domain']} ({record['service_type']}): {status}.")
    message = "\n".join(lines)
    response = requests.post(
        f"https://ntfy.sh/{topic}",
        data=message.encode("utf-8"),
        timeout=10,
    )
    response.raise_for_status()
    return "Notification sent."


if __name__ == "__main__":
    import sqlite3
    import requests

    try:
        init_db()
        print(send_notifications())
    except requests.RequestException:
        raise SystemExit("ntfy request failed. Check your connection and topic setting.")
    except (ValueError, sqlite3.Error) as error:
        raise SystemExit(str(error))
