import os
import sqlite3
from flask import Flask, redirect, render_template, request

import database as db
from notifications import days_remaining

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16384
db.init_db()


@app.get("/")
def index():
    return render_template(
        "index.html",
        records=db.list_services(),
        days_remaining=days_remaining,
    )


@app.post("/add")
def add():
    try:
        db.add_service(
            *(
                request.form.get(field, "")
                for field in ("customer", "service_type", "domain", "expires_on")
            )
        )
    except ValueError as error:
        return (
            render_template(
                "index.html",
                records=db.list_services(),
                days_remaining=days_remaining,
                error=str(error),
            ),
            400,
        )
    return redirect("/")


@app.errorhandler(sqlite3.Error)
def db_error(error):
    return "Database is unavailable.", 503


if __name__ == "__main__":
    app.run(port=int(os.getenv("PORT", "8000")))
