import sqlite3

conn = sqlite3.connect('identity.db', check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS citizens(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
identity_hash TEXT
)
''')

conn.commit()

def add_citizen(name, identity_hash):
    cursor.execute(
        "INSERT INTO citizens(name, identity_hash) VALUES (?,?)",
        (name, identity_hash)
    )
    conn.commit()

def get_all():
    cursor.execute("SELECT * FROM citizens")
    return cursor.fetchall()