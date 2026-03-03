import sqlite3

class SQLiteRepository:

    def __init__(self, db_name="control.db"):
        self.conn = sqlite3.connect(db_name)
        self._create_table()

    def _create_table(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS processed (
                id INTEGER PRIMARY KEY
            )
        """)
        self.conn.commit()

    def is_processed(self, student_id: int) -> bool:
        cursor = self.conn.execute(
            "SELECT 1 FROM processed WHERE id = ?",
            (student_id,)
        )
        return cursor.fetchone() is not None

    def mark_as_processed(self, student_id: int):
        self.conn.execute(
            "INSERT OR IGNORE INTO processed (id) VALUES (?)",
            (student_id,)
        )
        self.conn.commit()