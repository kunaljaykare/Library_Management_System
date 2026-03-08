import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
author TEXT,
quantity INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS issued_books(
id INTEGER PRIMARY KEY AUTOINCREMENT,
book TEXT,
student TEXT,
issue_date TEXT
)
""")

conn.commit()