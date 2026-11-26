# Hosting and Domain Tracker

A small hosting provider can track each customer's domain and hosting renewals from one local computer. One customer can hold both domain and hosting services for the same website with independent expiry dates. The web page adds and lists services, the CLI handles all CRUD operations and renewal filtering, and the notification script sends daily summaries via ntfy. All entry points share the same SQLite database (`tracker.db`) beside `database.py`, even when launched from another working directory.

## Setup and Run on Windows

Open PowerShell in the extracted `hosting-domain-tracker` folder with Python 3.10 or later installed:

```powershell
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:8000 in your browser. Enter a customer name, select `domain` or `hosting`, enter a bare ASCII domain such as `example.com`, and choose the expiry date. The table sorts records by expiry date (earliest first) and shows how many days remain or have passed. Press `Ctrl+C` to stop the server.

## CLI Usage

Run these commands from the project folder (use `python3` on macOS/Linux if needed):

```powershell
python cli.py --help
python cli.py --add --customer "Demo Shop" --type domain --domain example.com --expires 2027-05-10
python cli.py --list
python cli.py --days-left 7
python cli.py --update --id 1 --expires 2028-05-10
python cli.py --delete --id 1
```

- The ID `1` in the examples above is illustrative; use the actual service ID printed by `--add` or `--list`.
- `--days-left N` selects services where `0 <= days_remaining < N` (today through the next `N - 1` calendar days). Expired services (`days_remaining < 0`) and services with `N` or more days remaining are excluded.
- `--update` changes only the selected service's expiry date, leaving other services for the same customer and domain unchanged.
- `--delete` removes only the selected service ID.

## Storage and Validation

The first run creates `tracker.db` next to `database.py` (and automatically migrates data if an older `takip.db` exists in the same folder).

- `customers` table: stores `id` and a unique `name`.
- `services` table: stores `id`, `customer_id`, `service_type` (`domain` or `hosting`), `domain`, and `expires_on` (`YYYY-MM-DD`). A unique constraint on `(customer_id, service_type, domain)` prevents exact duplicates while allowing both a domain and a hosting record for the same customer and domain name.
- Both `app.py` and `cli.py` validate inputs through `validation.py` before writing to SQLite. Parameterized SQL queries keep names such as `O'Brien & Sons` safe, and Jinja2 escapes HTML output automatically.

## Phone Reminders with ntfy and Windows Task Scheduler

Subscribe in the ntfy phone app to a unique topic name of your choice on `ntfy.sh`. Use fictional domains for a classroom demo because anyone who knows an unprotected topic can subscribe.

Run a one-time check in PowerShell:

```powershell
$env:NTFY_TOPIC = "replace-with-your-own-random-topic"
python notifications.py
```

`notifications.py` sends one summary message per run for services with `0` to `6` days remaining (`0 <= days_remaining < 7`). It skips expired services and services with `7` or more days remaining. If no services match, it makes no HTTP request.

To schedule a daily check on Windows:

1. Save `NTFY_TOPIC` as a Windows user environment variable (for example: `[Environment]::SetEnvironmentVariable("NTFY_TOPIC", "your-random-topic", "User")`) and reopen PowerShell or Task Scheduler under that user account.
2. Find the exact Python executable path:
   ```powershell
   python -c "import sys; print(sys.executable)"
   ```
3. Open **Task Scheduler** and create a daily basic task at your chosen time.
4. Set **Program/script** to that exact `python.exe` path.
5. Set **Add arguments** to the quoted full path of `notifications.py`, for example:
   `"C:\path\to\hosting-domain-tracker\notifications.py"`
6. Run the task once with a qualifying record (0–6 days left) to confirm delivery on your phone.

## Project Structure

| File or directory | Purpose |
|---|---|
| `database.py` | Connects to `tracker.db`, initializes/migrates tables, and performs service CRUD. |
| `validation.py` | Validates customer names, service types, ASCII domain names, and `YYYY-MM-DD` dates. |
| `app.py` | Serves the local Flask web app (`/` and `/add`) on port `8000`. |
| `templates/index.html` | Single-page HTML form and service table. |
| `cli.py` | Command-line interface for adding, listing, filtering, updating, and deleting services. |
| `notifications.py` | Computes remaining days, filters upcoming renewals (0–6 days), and posts one ntfy summary. |
| `requirements.txt` | Lists `Flask` and `requests` (`sqlite3` is built into Python). |
| `contributions/` | Five individual student contribution records. |
| `Hosting-Domain-Tracker.pptx` | Short English presentation with working code excerpts. |
| `.gitignore` | Excludes local databases, caches, virtual environments, and ZIP archives. |

## Classroom Demo Flow

1. Add a domain in the web page (`http://127.0.0.1:8000`).
2. List it from the CLI (`python cli.py --list`).
3. Add hosting for the same customer and domain with a later expiry date.
4. Run `python cli.py --days-left 7` and `python notifications.py`.
5. Renew only the domain with `python cli.py --update --id <ID> --expires <DATE>` and refresh the web page.
6. Try an invalid date such as `2027-02-31` and confirm the existing record remains intact.

Each team member should record their actual changes, verification checks, and commit links in their file under `contributions/` before final submission.
