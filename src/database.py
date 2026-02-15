import sqlite3

DB_NAME = "events.db"


def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email_text TEXT,
            predicted_label TEXT,
            event_start TEXT,
            event_end TEXT,
            google_event_id TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def insert_event(email_text, label, start_time, end_time, google_event_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO events (
            email_text,
            predicted_label,
            event_start,
            event_end,
            google_event_id
        ) VALUES (?, ?, ?, ?, ?)
    """, (
        email_text,
        label,
        start_time.isoformat(),
        end_time.isoformat(),
        google_event_id
    ))

    conn.commit()
    conn.close()
