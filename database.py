import sqlite3


def create_database():
    connection = sqlite3.connect("history.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS url_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT NOT NULL,
            risk_score INTEGER NOT NULL,
            classification TEXT NOT NULL,
            warnings TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_history(url, score, result, warnings):
    connection = sqlite3.connect("history.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO url_history
        (url, risk_score, classification, warnings)
        VALUES (?, ?, ?, ?)
    """, (url, score, result, ", ".join(warnings)))

    connection.commit()
    connection.close()


def get_history():
    connection = sqlite3.connect("history.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM url_history ORDER BY id DESC"
    )

    records = cursor.fetchall()
    connection.close()

    return records


def get_statistics():
    connection = sqlite3.connect("history.db")
    cursor = connection.cursor()

    # Total URLs
    cursor.execute("SELECT COUNT(*) FROM url_history")
    total = cursor.fetchone()[0]

    # Suspicious URLs
    cursor.execute("""
        SELECT COUNT(*) FROM url_history
        WHERE LOWER(classification) LIKE '%suspicious%'
    """)
    suspicious = cursor.fetchone()[0]

    # URLs with no obvious warnings
    cursor.execute("""
        SELECT COUNT(*) FROM url_history
        WHERE LOWER(classification) LIKE '%no obvious warning%'
    """)
    no_warning = cursor.fetchone()[0]

    # Other / Invalid URLs
    other = total - suspicious - no_warning

    connection.close()

    return {
        "total": total,
        "suspicious": suspicious,
        "no_warning": no_warning,
        "other": other
    }

def delete_history():
    connection = sqlite3.connect("history.db")
    cursor = connection.cursor()

    cursor.execute("DELETE FROM url_history")

    connection.commit()
    connection.close()