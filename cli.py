import argparse
import sqlite3

import database as db
from notifications import days_remaining, upcoming_services


def main():
    parser = argparse.ArgumentParser(description="Hosting and Domain Tracker CLI")
    actions = parser.add_mutually_exclusive_group(required=True)
    actions.add_argument("--add", action="store_true", help="Add a new service")
    actions.add_argument("--list", action="store_true", help="List all services")
    actions.add_argument("--update", action="store_true", help="Update a service expiry date")
    actions.add_argument("--delete", action="store_true", help="Delete a service by ID")
    actions.add_argument(
        "--days-left",
        type=int,
        metavar="N",
        help="List services with 0 <= days remaining < N",
    )
    parser.add_argument("--customer", help="Customer name")
    parser.add_argument("--type", help="Service type (domain or hosting)")
    parser.add_argument("--domain", help="Domain name, e.g. example.com")
    parser.add_argument("--expires", help="Expiry date in YYYY-MM-DD format")
    parser.add_argument("--id", type=int, help="Service ID")
    args = parser.parse_args()

    required = set()
    if args.add:
        required = {"customer", "type", "domain", "expires"}
    elif args.update:
        required = {"id", "expires"}
    elif args.delete:
        required = {"id"}

    provided = {
        name for name in ("customer", "type", "domain", "expires", "id")
        if getattr(args, name) is not None
    }
    if provided != required:
        expected = ", ".join("--" + name for name in sorted(required)) or "none"
        parser.error(f"Missing or extra options. Required options for this command: {expected}")
    if args.id is not None and not 1 <= args.id <= 2**63 - 1:
        parser.error("Enter a valid positive service ID.")
    if args.days_left is not None and args.days_left < 1:
        parser.error("Days left must be a positive integer.")

    try:
        db.init_db()
        if args.add:
            service_id = db.add_service(args.customer, args.type, args.domain, args.expires)
            print("Added service ID:", service_id)
        elif args.update:
            db.update_expiry(args.id, args.expires)
            print("Expiry date updated.")
        elif args.delete:
            db.delete_service(args.id)
            print("Service deleted.")
        else:
            records = db.list_services()
            if args.days_left is not None:
                records = upcoming_services(records, args.days_left)
            print("ID | Customer | Type | Domain | Expiry Date | Days Left")
            for record in records:
                print(*record, days_remaining(record["expires_on"]), sep=" | ")
            if not records:
                print("No records found.")
    except (ValueError, sqlite3.Error) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
