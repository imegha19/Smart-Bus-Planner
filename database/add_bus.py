import sqlite3

conn = sqlite3.connect("database/bus.db")

cursor = conn.cursor()

buses = [
    ('601', 'Rohini', 'Noida', '08:00', '09:00'),
    ('712', 'Noida', 'Gurgaon', '10:00', '11:00'),
    ('801', 'Kalkaji', 'Nehru Place', '12:00', '12:30'),
    ('901', 'Dwarka', 'Rohini', '15:00', '16:00'),
    ('433', 'Connaught Place', 'Dwarka', '09:00', '10:00'),
    ('505', 'Nehru Place', 'Noida', '11:00', '12:00'),
    ('620', 'Rohini', 'Connaught Place', '07:30', '08:30'),
    ('721', 'Gurgaon', 'Dwarka', '17:00', '18:00'),
    ('811', 'Noida', 'Kalkaji', '13:00', '14:00'),
    ('455', 'ISBT', 'Rohini', '08:30', '09:15')
]

cursor.executemany("""
INSERT INTO routes
(bus_number, source, destination, departure_time, arrival_time)
VALUES (?, ?, ?, ?, ?)
""", buses)

cursor.execute("""
INSERT INTO routes
(bus_number, source, destination, departure_time, arrival_time)

VALUES
('801','Kalkaji','Rohini','12:00','13:00')
""")
cursor.execute("""
INSERT INTO routes
(bus_number, source, destination, departure_time, arrival_time)

VALUES
('920','Kalkaji','Rohini','14:00','15:00')
""")
conn.commit()

print("Buses added successfully!")

conn.close()