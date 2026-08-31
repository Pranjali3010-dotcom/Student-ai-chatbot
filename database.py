import sqlite3
from datetime import datetime

DB_PATH = "chat_history.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_question TEXT NOT NULL,
            predicted_intent TEXT,
            bot_response TEXT,
            confidence REAL,
            feedback TEXT,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def log_chat(user_question, predicted_intent, bot_response, confidence):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO chats
        (user_question, predicted_intent, bot_response, confidence, created_at)
        VALUES (?, ?, ?, ?, ?)
    """, (
        user_question,
        predicted_intent,
        bot_response,
        confidence,
        datetime.now().isoformat()
    ))

    chat_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return chat_id


def update_feedback(chat_id, feedback):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE chats
        SET feedback = ?
        WHERE id = ?
    """, (feedback, chat_id))

    conn.commit()
    conn.close()


def get_stats():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM chats")
    total_chats = cursor.fetchone()[0]

    cursor.execute("""
        SELECT predicted_intent, COUNT(*) as count
        FROM chats
        GROUP BY predicted_intent
        ORDER BY count DESC
        LIMIT 5
    """)

    top_intents = cursor.fetchall()

    conn.close()

    return {
        "total_chats": total_chats,
        "top_intents": top_intents
    }
