import sqlite3

conn = sqlite3.connect("herd.db")
with open("schema.sql") as f:
    conn.executescript(f.read())
conn.commit()

cur = conn.execute("SELECT name FROM sqlite_master WHERE type='table';")
print("Tables created:", [row[0] for row in cur.fetchall()])

conn.close()