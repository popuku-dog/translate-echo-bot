import sqlite3
import os

DB_FILE = os.getenv("DB_FILE", "user_languages.db")


def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS user_languages (
            group_id TEXT NOT NULL,
            user_id TEXT NOT NULL,
            language TEXT NOT NULL,
            PRIMARY KEY (group_id, user_id)
        )
    """)
    conn.commit()
    conn.close()


def set_user_lang(group_id, user_id, language):
    conn = get_db_connection()
    # Use INSERT OR REPLACE to handle both new and existing users
    conn.execute(
        """
        INSERT OR REPLACE INTO user_languages (group_id, user_id, language)
        VALUES (?, ?, ?)
    """,
        (group_id, user_id, language),
    )
    conn.commit()
    conn.close()


def get_user_lang(group_id, user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT language FROM user_languages WHERE group_id = ? AND user_id = ?",
        (group_id, user_id),
    )
    result = cursor.fetchone()
    conn.close()
    return result["language"] if result else None


def get_other_users_langs(group_id, exclude_user_id):
    """Get languages of all users in the group except the excluded user."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT user_id, language FROM user_languages WHERE group_id = ? AND user_id != ?",
        (group_id, exclude_user_id),
    )
    results = cursor.fetchall()
    conn.close()
    return {row["user_id"]: row["language"] for row in results}


def is_group_initialized(group_id):
    """Check if any user in the group has set a language."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT 1 FROM user_languages WHERE group_id = ? LIMIT 1", (group_id,)
    )
    result = cursor.fetchone()
    conn.close()
    return result is not None
