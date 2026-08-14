import sqlite3

# Create (or open) the database
conn = sqlite3.connect("database/users.db")

# Create a cursor
cursor = conn.cursor()

# Create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    password TEXT NOT NULL
)
""")

# Insert sample users
cursor.execute("""
INSERT INTO users (username, password)
VALUES ('admin', 'admin123')
""")

cursor.execute("""
INSERT INTO users (username, password)
VALUES ('krishna', 'hello123')
""")

conn.commit()
conn.close()

print("Database created successfully!")