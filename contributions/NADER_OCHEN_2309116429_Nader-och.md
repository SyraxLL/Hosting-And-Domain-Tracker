# Nader Ochen

Student ID: 2309116429

GitHub: Nader-och

Assigned area: SQLite schema and service CRUD in database.py.

## Actual contributions

- Designed the SQLite schema with two tables: `customers` and `services`. Each service links to its customer with a foreign key (`customer_id` → `customers.id`), so one customer can have many services.
- Added database rules: `UNIQUE` customer names, a `CHECK` that only allows `domain` or `hosting`, and a `UNIQUE (customer_id, service_type, domain)` rule to block duplicate services.
- Wrote the CRUD functions: `add_service`, `list_services` (with a `JOIN` sorted by expiry date), `update_expiry` and `delete_service`.
- Used `?` placeholders in every query so names like `O'Brien & Sons` are stored safely and input can never become SQL code.
- `update_expiry` and `delete_service` check `rowcount` and raise `ValueError("Service not found.")` when the ID does not exist.

## Verification

- Added the same domain twice for "Demo Shop" → `Error: This service is already recorded for this customer.`
- `python cli.py --update --id 999 --expires 2027-01-01` → `Error: Service not found.`
- Added "O'Brien & Sons", deleted it with `--delete --id 3`, then `--list` no longer showed it.

## Commit references

- https://github.com/SyraxLL/Hosting-And-Domain-Tracker/commit/2423cf05e8f39cbbac4924480797db3128e9b2a5
