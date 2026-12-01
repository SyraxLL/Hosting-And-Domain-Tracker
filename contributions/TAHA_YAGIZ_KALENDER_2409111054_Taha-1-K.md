# Taha Yağız Kalender

Student ID: 2409111054

GitHub: Taha-1-K

Assigned area: Flask routes and the HTML form and table.

## Actual contributions

- Wrote `app.py`, the Flask web app with two routes: `GET /` shows all services, and `POST /add` saves a new one.
- Invalid input is caught as `ValueError`, and the page is shown again with the error message and HTTP status 400. Database errors return 503.
- Limited the request size to 16 KB with `MAX_CONTENT_LENGTH`.
- Wrote `templates/index.html`, a form (customer, service type, domain, expiry date) and a table sorted by expiry date that shows "N days left", "Today" or "N days overdue".

## Verification

- A customer named `<script>alert(1)</script>` was shown as plain text, because Jinja2 escaped it.
- A form with missing fields → status 400. A bad date (`2027-13-01`) → status 400.
- A 20 KB request → status 413 (too large).
- `GET /add` → status 405, because the route only accepts POST.

## Commit references

- https://github.com/SyraxLL/Hosting-And-Domain-Tracker/commit/0cbca37bb651f76eee79e488da4bcaf4c42de7c3
