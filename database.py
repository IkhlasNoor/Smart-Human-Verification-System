import hashlib
import hmac
import os
import sqlite3

DB_NAME = "app_data.db"


def run_query(sql, params=()):
    db = sqlite3.connect(DB_NAME)
    try:
        rows = db.execute(sql, params).fetchall()
        db.commit()
        return rows
    finally:
        db.close()


def create_table():
    run_query("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL)""")


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt, 600000).hex()


def signup(name, email, password):
    salt = os.urandom(16)
    stored = salt.hex() + ":" + hash_password(password, salt)
    try:
        run_query(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name.strip(), email.strip().lower(), stored))
        return True
    except sqlite3.IntegrityError:
        return False


def login(email, password):
    rows = run_query(
        "SELECT name, password FROM users WHERE email = ?",
        (email.strip().lower(),))
    if rows:
        name, stored = rows[0]
        salt, saved = stored.split(":")
        entered = hash_password(password, bytes.fromhex(salt))
        if hmac.compare_digest(entered, saved):
            return name
    return None