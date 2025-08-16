import sqlite3
DB_NAME = 'table.db'

def create_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory =sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def create_table():
    with create_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS groups (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
                );
            """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                group_id INTEGER,
                FOREIGN KEY (group_id) REFERENCES  groups(id) ON DELETE SET NULL
            );
            """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS teachers(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
                );
            """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS subjects(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name_subjects TEXT NOT NULL,
                teacher_id INTEGER,
                FOREIGN KEY(teacher_id) REFERENCES  teachers(id) ON DELETE SET NULL
            );
            """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS grades(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                subjects_id INTEGER NOT NULL,
                students_id INTEGER NOT NULL,
                grades INTEGER NOT NULL,
                FOREIGN KEY(subjects_id) REFERENCES  subjects(id)ON DELETE CASCADE,
                FOREIGN KEY(students_id) REFERENCES  students(id) ON DELETE CASCADE
            );
            """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS magazine(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                assessments  INTEGER NOT NULL CHECK(assessments BETWEEN 1 AND 12),
                subjects_id INTEGER NOT NULL,
                students_id INTEGER NOT NULL,
                data_assessments TEXT NOT NULL DEFAULT (DATETIME('now','localtime')),
                FOREIGN KEY(subjects_id) REFERENCES  subjects(id) ON DELETE CASCADE,
                FOREIGN KEY(students_id) REFERENCES  students(id) ON DELETE CASCADE
            );
            
            """)