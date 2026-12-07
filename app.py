import sqlite3
from datetime import datetime
from flask import Flask, jsonify, render_template, request
app = Flask(__name__)
DB_NAME = "notes.db"
def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn
def init_db():
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
@app.route("/")
def index():
    return render_template("index.html")
@app.route("/api/notes", methods=["GET"])
def get_notes():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT id, content, created_at FROM notes ORDER BY id DESC"
        ).fetchall()
    return jsonify([dict(row) for row in rows])
@app.route("/api/notes", methods=["POST"])
def add_note():
    data = request.get_json(silent=True) or {}
    content = (data.get("content") or "").strip()
    if not content:
        return jsonify({"error": "Note cannot be empty"}), 400
    created_at = datetime.now().strftime("%b %d, %I:%M %p")
    with get_db() as conn:
        cur = conn.execute(
            "INSERT INTO notes (content, created_at) VALUES (?, ?)",
            (content, created_at),
        )
        note_id = cur.lastrowid
    return jsonify({"id": note_id, "content": content, "created_at": created_at}), 201
if __name__ == "__main__":
    init_db()
    app.run(debug=True)