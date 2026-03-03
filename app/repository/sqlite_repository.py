import sqlite3

class StudentRepository:

    def __init__(self, db_path: str = "students.db"):
        self.connection = sqlite3.connect(db_path)
        self._create_table()

    def _create_table(self):
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                cpf TEXT UNIQUE NOT NULL
            )
        """)
        self.connection.commit()

    def exists(self, cpf: str) -> bool:
        cursor = self.connection.execute(
            "SELECT 1 FROM students WHERE cpf = ?",
            (cpf,)
        )
        return cursor.fetchone() is not None

    def save(self, full_name: str, cpf: str):
        self.connection.execute(
            "INSERT INTO students (full_name, cpf) VALUES (?, ?)",
            (full_name, cpf)
        )
        self.connection.commit()