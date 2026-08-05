import sqlite3
from pathlib import Path

from src.database.schema import DATABASE_SCHEMA
from src.utils.constants import DATABASE_DIRECTORY, DATABASE_NAME

class DatabaseManager:

    def __init__(self):

        project_root = Path(__file__).resolve().parents[2]

        self.data_dir = project_root / DATABASE_DIRECTORY
        self.data_dir.mkdir(exist_ok=True)

        self.db_path = self.data_dir / DATABASE_NAME

        self._connect()
        self._initialize_database()


    def _connect(self):

        self.conn = sqlite3.connect(self.db_path)

        cursor = self.conn.cursor()
        cursor.execute('PRAGMA foreign_keys = ON;')


    def _initialize_database(self):

        cursor = self.conn.cursor()
        cursor.executescript(DATABASE_SCHEMA)
        self.conn.commit()


    def close(self):

        if self.conn:
            self.conn.close()
            self.conn = None