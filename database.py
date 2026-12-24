
import sqlite3

DB_NAME = "smartcampus.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS faqs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            category TEXT DEFAULT 'General'
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT NOT NULL,
            bot_response TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM faqs")

    if cursor.fetchone()[0] == 0:
        default_faqs = [
            ("What courses are available?",
             "We offer B.Tech courses in CSE, ECE, EEE, and Mechanical Engineering.",
             "Courses"),

            ("What is the college admission process?",
             "You can apply through the official admission process. Contact the admission office for details.",
             "Admissions"),

            ("What are the college timings?",
             "The regular college timings are 9:00 AM to 4:00 PM.",
             "General"),

            ("Where is the college located?",
             "Please contact the college office for the campus address.",
             "General"),

            ("Is hostel facility available?",
             "Please contact the college administration for hostel availability and fees.",
             "Facilities"),

            ("What is the fee structure?",
             "Contact the accounts department for the latest fee structure.",
             "Fees"),

            ("Does the college provide placements?",
             "The college placement department provides career guidance and placement assistance.",
             "Placements"),

            ("How can I contact the college?",
             "You can contact the college office during working hours.",
             "Contact")
        ]

        cursor.executemany(
            "INSERT INTO faqs (question, answer, category) VALUES (?, ?, ?)",
            default_faqs
        )

    conn.commit()
    conn.close()


def get_all_faqs():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, question, answer, category FROM faqs")
    faqs = cursor.fetchall()

    conn.close()
    return faqs


def save_chat(user_message, bot_response):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO chat_history (user_message, bot_response) VALUES (?, ?)",
        (user_message, bot_response)
    )

    conn.commit()
    conn.close()
