import os
import sqlite3
import string
import random
from flask import Flask, request, jsonify, redirect

app = Flask(__name__)

DB_PATH = os.getenv("DB_PATH", "/data/urls.db")

def get_db():
    os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS urls (
                code TEXT PRIMARY KEY,
                long_url TEXT NOT NULL,
                clicks INTEGER DEFAULT 0
            )
        """)

def generate_code(length=6):
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars, k=length))

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/shorten", methods=["POST"])
def shorten():
    data = request.get_json(silent=True) or {}
    long_url = data.get("url", "").strip()
    if not long_url.startswith(("http://", "https://")):
        return jsonify({"error": "Valid http/https URL required"}), 400

    code = generate_code()
    with get_db() as conn:
        conn.execute("INSERT INTO urls (code, long_url) VALUES (?, ?)", (code, long_url))
    return jsonify({"short_code": code, "short_url": f"/{code}"}), 201

@app.route("/<code>", methods=["GET"])
def resolve(code):
    with get_db() as conn:
        row = conn.execute("SELECT long_url FROM urls WHERE code = ?", (code,)).fetchone()
        if not row:
            return jsonify({"error": "Not found"}), 404
        conn.execute("UPDATE urls SET clicks = clicks + 1 WHERE code = ?", (code,))
    return redirect(row["long_url"], code=302)

init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
