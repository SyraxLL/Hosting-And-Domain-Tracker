import os
import sqlite3
from contextlib import closing
from pathlib import Path

from validation import validate_date, validate_record

DEFAULT_DB_PATH = Path(__file__).with_name("tracker.db")
DB_PATH = Path(os.getenv("TRACKER_DB_PATH")) if os.getenv("TRACKER_DB_PATH") else DEFAULT_DB_PATH


def connect():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


def _create_tables(db):
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE
        );
        CREATE TABLE IF NOT EXISTS services (
            id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL REFERENCES customers(id),
            service_type TEXT NOT NULL CHECK (service_type IN ('domain', 'hosting')),
            domain TEXT NOT NULL,
            expires_on TEXT NOT NULL,
            UNIQUE (customer_id, service_type, domain)
        );
        """
    )


def _migrate_legacy_tables(db):
    tables = {
        row["name"]
        for row in db.execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall()
    }
    if "musteriler" in tables and "hizmetler" in tables:
        db.execute("INSERT OR IGNORE INTO customers (id, name) SELECT id, ad FROM musteriler")
        db.execute(
            """
            INSERT OR IGNORE INTO services (id, customer_id, service_type, domain, expires_on)
            SELECT id, musteri_id, tur, alan, bitis FROM hizmetler
            """
        )
        db.execute("DROP TABLE hizmetler")
        db.execute("DROP TABLE musteriler")


def _migrate_legacy_file():
    legacy_path = DB_PATH.with_name("takip.db")
    if DB_PATH.exists() or DB_PATH.name == "takip.db" or not legacy_path.exists():
        return
    with closing(sqlite3.connect(legacy_path)) as old_db, closing(connect()) as new_db, new_db:
        old_db.row_factory = sqlite3.Row
        _create_tables(new_db)
        old_tables = {
            row["name"]
            for row in old_db.execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall()
        }
        if "musteriler" in old_tables and "hizmetler" in old_tables:
            for row in old_db.execute("SELECT id, ad FROM musteriler ORDER BY id"):
                new_db.execute("INSERT INTO customers (id, name) VALUES (?, ?)", (row["id"], row["ad"]))
            for row in old_db.execute(
                "SELECT id, musteri_id, tur, alan, bitis FROM hizmetler ORDER BY id"
            ):
                new_db.execute(
                    """
                    INSERT INTO services (id, customer_id, service_type, domain, expires_on)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (row["id"], row["musteri_id"], row["tur"], row["alan"], row["bitis"]),
                )


def init_db():
    _migrate_legacy_file()
    with closing(connect()) as db, db:
        _create_tables(db)
        _migrate_legacy_tables(db)


def add_service(customer, service_type, domain, expires_on):
    customer, service_type, domain, expires_on = validate_record(
        customer, service_type, domain, expires_on
    )
    with closing(connect()) as db, db:
        db.execute(
            "INSERT INTO customers (name) VALUES (?) ON CONFLICT(name) DO NOTHING",
            (customer,),
        )
        customer_id = db.execute(
            "SELECT id FROM customers WHERE name = ?", (customer,)
        ).fetchone()["id"]
        try:
            cursor = db.execute(
                """
                INSERT INTO services (customer_id, service_type, domain, expires_on)
                VALUES (?, ?, ?, ?)
                """,
                (customer_id, service_type, domain, expires_on),
            )
        except sqlite3.IntegrityError:
            raise ValueError("This service is already recorded for this customer.") from None
        return cursor.lastrowid


def list_services():
    with closing(connect()) as db:
        return db.execute(
            """
            SELECT s.id, c.name AS customer, s.service_type, s.domain, s.expires_on
            FROM services AS s
            JOIN customers AS c ON c.id = s.customer_id
            ORDER BY s.expires_on, s.id
            """
        ).fetchall()


def update_expiry(service_id, expires_on):
    with closing(connect()) as db, db:
        result = db.execute(
            "UPDATE services SET expires_on = ? WHERE id = ?",
            (validate_date(expires_on), service_id),
        )
        if result.rowcount == 0:
            raise ValueError("Service not found.")


def delete_service(service_id):
    with closing(connect()) as db, db:
        result = db.execute("DELETE FROM services WHERE id = ?", (service_id,))
        if result.rowcount == 0:
            raise ValueError("Service not found.")
