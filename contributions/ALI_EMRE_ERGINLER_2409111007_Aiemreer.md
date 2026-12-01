# Ali Emre Erginler

Student ID: 2409111007

GitHub: Aiemreer

Assigned area: Renewal calculations, ntfy and daily reminder setup.

## Actual contributions

- Wrote `notifications.py`.
- `days_remaining()` calculates the days left until a service expires, using `datetime.date`.
- `upcoming_services()` keeps only services with 0 to N-1 days left. The CLI and the web page reuse these two functions.
- `send_notifications()` builds one summary message ("due today", "1 day left", "N days left") and sends it to the phone with an HTTP POST to ntfy using `requests`, with a 10-second timeout.
- The ntfy topic comes from the `NTFY_TOPIC` environment variable and is checked with a regular expression before any request is sent.

## Verification

- With a domain expiring in 4 days and hosting in 90 days, `python cli.py --days-left 7` showed only the domain.
- `python notifications.py` without `NTFY_TOPIC` → `Set NTFY_TOPIC to 1-64 letters, digits, hyphens, or underscores.`
- `NTFY_TOPIC="../evil"` was rejected with the same message, and no request was sent.

## Commit references

- https://github.com/SyraxLL/Hosting-And-Domain-Tracker/commit/2db8642927438cdb8b7701a4aafc7892bfa95723
