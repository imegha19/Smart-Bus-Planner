import sqlite3

conn = sqlite3.connect("database/bus.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE routes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bus_number TEXT,
    source TEXT,
    destination TEXT,
    departure_time TEXT,
    arrival_time TEXT
)
""")

cursor.execute("""
INSERT INTO routes
(bus_number, source, destination, departure_time, arrival_time)

VALUES
('543', 'Kalkaji', 'Rohini', '18:00', '19:00')
""")
conn.commit()

print("Database created successfully!")

conn.close()