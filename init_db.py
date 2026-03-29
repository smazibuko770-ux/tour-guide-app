import sqlite3

conn = sqlite3.connect('database.db')

conn.execute('''
CREATE TABLE bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    tour TEXT,
    date TEXT
)
''')

conn.close()

print("Database created!")
