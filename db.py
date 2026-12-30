import sqlite3
from pathlib import Path
from flask import g

BASE = Path(__file__).parent / "database"

def connect():
    con = sqlite3.connect(BASE / "housing.db")
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con

def get():
    if "db" not in g:
        g.db = connect()
    return g.db

def close(_=None):
    if "db" in g:
        g.pop("db").close()

def init(app):
    con = connect()
    properties_exists = con.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='properties'").fetchone()
    if properties_exists:
        columns = {row["name"] for row in con.execute("PRAGMA table_info(properties)").fetchall()}
        if "status" not in columns:
            con.execute("ALTER TABLE properties ADD COLUMN status TEXT NOT NULL DEFAULT 'approved'")
    con.executescript((BASE / "schema.sql").read_text())
    columns = {row["name"] for row in con.execute("PRAGMA table_info(properties)").fetchall()}
    if "status" not in columns:
        con.execute("ALTER TABLE properties ADD COLUMN status TEXT NOT NULL DEFAULT 'approved'")
    con.execute("UPDATE properties SET status = 'approved' WHERE status IS NULL OR status = ''")
    con.commit()
    con.close()
