import sqlite3

conn = sqlite3.connect('student_grades.db')
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        roll_no INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE,
        age INTEGER NOT NULL,
        class_name TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS marks (
        roll_no INTEGER  REFERENCES users(roll_no),
        python INTEGER,
        Mathematics INTEGER,
        English INTEGER,
        physics INTEGER,
        Data_Analysis INTEGER
    )
""")    

conn.commit()
conn.close()