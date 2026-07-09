import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    author TEXT NOT NULL,
    publisher TEXT NOT NULL,
    price REAL NOT NULL,
    image TEXT NOT NULL
)
""")

conn.commit()
conn.close()

print("Database Created Successfully!")