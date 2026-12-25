import os
import sqlite3
from datetime import datetime, timezone

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "notes.db")
MAX_LENGTH = 2000


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS notes (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   text TEXT NOT NULL,
                   created_at TEXT NOT NULL
               )"""
        )


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/notes")
def list_notes():
    conn = get_db()
    rows = conn.execute(
        "SELECT id, text, created_at FROM notes ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


@app.post("/notes")
def create_note():
    data = request.get_json(silent=True) or {}
    text = data.get("text")
    if not isinstance(text, str) or not text.strip():
        return jsonify({"error": "Note text can't be empty."}), 400
    text = text.strip()
    if len(text) > MAX_LENGTH:
        return jsonify({"error": f"Note must be {MAX_LENGTH} characters or fewer."}), 400

    created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    conn = get_db()
    with conn:
        cur = conn.execute(
            "INSERT INTO notes (text, created_at) VALUES (?, ?)", (text, created_at)
        )
    note = {"id": cur.lastrowid, "text": text, "created_at": created_at}
    conn.close()
    return jsonify(note), 201


init_db()

if __name__ == "__main__":
    app.run(debug=True)
