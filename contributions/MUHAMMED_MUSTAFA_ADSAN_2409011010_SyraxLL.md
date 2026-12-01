# Muhammed Mustafa Adsan

Student ID: 2409011010

GitHub: SyraxLL

Assigned area: Input validation, integration checks, README and presentation.

## Actual contributions

- Wrote `validation.py`, which checks every record before it is saved: customer name 1–100 characters, service type `domain` or `hosting`, a valid ASCII domain name, and a real date in `YYYY-MM-DD` format.
- Domain check: at most 253 characters, at least two parts, each part 1–63 letters/digits/hyphens and not starting or ending with a hyphen.
- Date check uses `date.fromisoformat()` and compares the result back to the input, so impossible dates and other formats are rejected.
- Created the repository, `README.md`, `requirements.txt` and `.gitignore` (excludes databases, caches and virtual environments).

## Verification

- `--expires 2027-02-31` → `Error: Enter a valid date in YYYY-MM-DD format.`
- `--domain "exämple.com"` → `Error: Domain name is invalid.`
- `--domain "a.com' OR 1=1 --"` → `Error: Domain name is invalid.`
- A 101-character customer name → `Error: Customer name must be 1 to 100 characters.`

## Commit references

- https://github.com/SyraxLL/Hosting-And-Domain-Tracker/commit/931b1b5a4ee06707438a609d86db96835b81cd0a
