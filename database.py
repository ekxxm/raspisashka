import sqlite3

def create_connection():
    connection = sqlite3.connect("raspisashka.db")
    return connection

def create_tables():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS groups (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS teachers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS classrooms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            capacity INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS lessons (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            group_id INTEGER,
            teacher_id INTEGER,
            classroom_id INTEGER,
            subject_id INTEGER,
            day_of_week TEXT,
            lesson_number INTEGER,
            FOREIGN KEY (group_id) REFERENCES groups(id),
            FOREIGN KEY (teacher_id) REFERENCES teachers(id),
            FOREIGN KEY (classroom_id) REFERENCES classrooms(id),
            FOREIGN KEY (subject_id) REFERENCES subjects(id)
        )
    """)

    connection.commit()
    connection.close()

def add_group(name):
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO groups (name) VALUES (?)",
        (name,)
    )

    connection.commit()
    connection.close()

def get_groups():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM groups")
    groups = cursor.fetchall()

    connection.close()
    return groups

def delete_group(group_id):
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM groups WHERE id = ?",
        (group_id,)
    )

    connection.commit()
    connection.close()