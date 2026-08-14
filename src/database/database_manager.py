import sqlite3
from pathlib import Path

from src.models.security import Security
from src.database.schema import DATABASE_SCHEMA
from src.utils.constants import DATABASE_DIRECTORY, DATABASE_NAME

class DatabaseManager:

    def __init__(self):

        project_root = Path(__file__).resolve().parents[2]

        self.data_dir = project_root / DATABASE_DIRECTORY
        self.data_dir.mkdir(exist_ok=True)

        self.db_path = self.data_dir / DATABASE_NAME

        self._initialize_database()


    def _connect(self):

        conn = sqlite3.connect(self.db_path)

        cursor = conn.cursor()
        cursor.execute('PRAGMA foreign_keys = ON;')

        return conn


    def _initialize_database(self):

        conn = self._connect()

        try:
            cursor = conn.cursor()
            cursor.executescript(DATABASE_SCHEMA)
            conn.commit()
        finally: 
            conn.close()


    def create_security(self, security : Security) -> None:
        """
        Create the Security record for the VaultPass vault
        """

        conn = self._connect()

        try:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO security (
                    password_hash,
                    password_salt,
                    encryption_salt,
                    created_at
                )
                VALUES (?,?,?,?)
                """,
                (
                    security.password_hash,
                    security.password_salt,
                    security.encryption_salt,
                    security.created_at,
                ),

            )

            conn.commit()

        finally:
            conn.close()


    def get_security(self) -> Security | None:
        """
        Retrieve the Security record for the VaultPass vault.
        """

        conn = self._connect()

        try:
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT 
                    id,
                    password_hash,
                    password_salt,
                    encryption_salt,
                    created_at
                FROM security
                LIMIT 1
                """
            )

            row = cursor.fetchone()

            if row is None:
                return None

            return Security(
                id= row[0],
                password_hash= row[1],
                password_salt=row[2],
                encryption_salt=row[3],
                created_at=row[4],
            )
        
        finally:
            conn.close()