import sqlite3
from pathlib import Path

from src.models.security import Security
from src.models.account import Account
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


    def create_account(self, account: Account) -> None:
        """
        Create an Account record in the VaultPass database.
        """

        conn = self._connect()

        try:
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO Account (
                    title,
                    username,
                    email,
                    password,
                    website_url,
                    category,
                    notes,
                    favorite,
                    archived,
                    created_at,
                    updated_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    account.title,
                    account.username,
                    account.email,
                    account.password,
                    account.website_url,
                    account.category,
                    account.notes,
                    int(account.favorite),
                    int(account.archived),
                    account.created_at,
                    account.updated_at,
                ),
            )

            conn.commit()

        finally:
            conn.close()


    def get_accounts(self) -> list[Account]:
        """
        Retrieve all Account records from the VaultPass database.
        """

        conn = self._connect()

        try:
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT
                    id,
                    title,
                    username,
                    email,
                    password,
                    website_url,
                    category,
                    notes,
                    favorite,
                    archived,
                    created_at,
                    updated_at
                FROM Account
                ORDER BY id
                """
            )

            rows = cursor.fetchall()

            accounts = []

            for row in rows:
                account = Account(
                    id=row[0],
                    title=row[1],
                    username=row[2],
                    email=row[3],
                    password=row[4],
                    website_url=row[5],
                    category=row[6],
                    notes=row[7],
                    favorite=bool(row[8]),
                    archived=bool(row[9]),
                    created_at=row[10],
                    updated_at=row[11],
                )

                accounts.append(account)

            return accounts

        finally:
            conn.close()


    def get_account(self, account_id: int) -> Account | None:
        """
        Retrieve an Account by its ID.
        """

        conn = self._connect()

        try:
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT 
                    id,
                    title,
                    username,
                    email,
                    password,
                    website_url,
                    category,
                    notes,
                    favorite,
                    archived,
                    created_at,
                    updated_at
                FROM Account 
                WHERE id = ?
                """,
                (account_id,),
            )

            row = cursor.fetchone()

            if row is None:
                return None

            return Account(
                id=row[0],
                title=row[1],
                username=row[2],
                email=row[3],
                password=row[4],
                website_url=row[5],
                category=row[6],
                notes=row[7],
                favorite=bool(row[8]),
                archived=bool(row[9]),
                created_at=row[10],
                updated_at=row[11],
            )

        finally:
            conn.close()


    def update_account(self, account: Account) -> None:
        """
        Update an existing Account record in the VaultPass database.
        """

        conn = self._connect()

        try:
            cursor = conn.cursor()

            cursor.execute(
                """
                UPDATE Account
                SET
                    title = ?,
                    username = ?,
                    email = ?,
                    password = ?,
                    website_url = ?,
                    category = ?,
                    notes = ?,
                    favorite = ?,
                    archived = ?,
                    created_at = ?,
                    updated_at = ?
                WHERE id = ?
                """,
                (
                    account.title,
                    account.username,
                    account.email,
                    account.password,
                    account.website_url,
                    account.category,
                    account.notes,
                    int(account.favorite),
                    int(account.archived),
                    account.created_at,
                    account.updated_at,
                    account.id,
                ),
            )

            conn.commit()

        finally:
            conn.close()

    def delete_account(self, account_id: int) -> None:
        """
        Delete an existing Account by its ID.
        """

        conn = self._connect()

        try:
            cursor = conn.cursor()

            cursor.execute(
                """
                DELETE FROM Account
                WHERE id = ?
                """,
                (account_id,),
            )

            conn.commit()

        finally:
            conn.close()