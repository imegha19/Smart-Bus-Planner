import sqlite3

conn = sqlite3.connect("database/bus.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM routes")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()