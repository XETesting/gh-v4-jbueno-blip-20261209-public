"""QA fixture: intentionally vulnerable so code scanning has an alert to report.

Never import, run, or deploy this file. It is not part of the Meridian API.
"""
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/qa/tasks")
def find_tasks():
    title = request.args.get("title", "")
    conn = sqlite3.connect("qa.db")
    rows = conn.execute(f"SELECT id, title FROM tasks WHERE title = '{title}'").fetchall()
    return {"tasks": rows}
