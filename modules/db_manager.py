import sqlite3

DB_NAME = "database/email_system.db"

# =========================================
# DATABASE CONNECTION
# =========================================

def get_connection():

    return sqlite3.connect(DB_NAME)

# =========================================
# CREATE TABLES
# =========================================

def create_tables():

    conn = get_connection()

    cursor = conn.cursor()

    # =====================================
    # CONTACTS TABLE
    # =====================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS contacts (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,

        email TEXT NOT NULL UNIQUE
    )
    """)

    # =====================================
    # REMINDERS TABLE
    # =====================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reminders (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,

        email TEXT NOT NULL,

        event TEXT NOT NULL,

        category TEXT,

        priority TEXT,

        reminder_date TEXT,

        reminder_time TEXT,

        status TEXT
    )
    """)

    # =====================================
    # EMAIL LOGS TABLE
    # =====================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS email_logs (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        recipient TEXT,

        subject TEXT,

        status TEXT,

        sent_at TEXT
    )
    """)

    # =====================================
    # EMAIL TEMPLATES TABLE
    # =====================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS templates (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        template_name TEXT,

        subject TEXT,

        body TEXT
    )
    """)

    conn.commit()

    conn.close()

# =========================================
# RESET REMINDERS TABLE (OPTIONAL)
# =========================================

def reset_reminders_table():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DROP TABLE IF EXISTS reminders"
    )

    conn.commit()

    conn.close()

    create_tables()