from src.database.database_manager import DatabaseManager
from src.models.account import Account
from src.services.encryption_service import EncryptionService


class VaultService:
    """
    Responsible for managing VaultPass accounts.
    """

    def __init__(
        self,
        database: DatabaseManager,
        encryption: EncryptionService,
    ):
        self.database = database
        self.encryption = encryption


    def create_account(self, account: Account) -> None:
        encrypted_password = self.encryption.encrypt(
            account.password
        )

        encrypted_account = Account(
            title=account.title,
            password=encrypted_password,
            username=account.username,
            email=account.email,
            website_url=account.website_url,
            category=account.category,
            notes=account.notes,
            favorite=account.favorite,
            archived=account.archived,
            created_at=account.created_at,
            updated_at=account.updated_at,
            id=account.id,
        )

        self.database.create_account(encrypted_account)


    def get_accounts(self) -> list[Account]:
        """
        Retrieve all accounts from the vault.
        """

        encrypted_accounts = self.database.get_accounts()

        accounts = []

        for account in encrypted_accounts:
            decrypted_password = self.encryption.decrypt(
                account.password
            )

            decrypted_account = Account(
                title=account.title,
                password=decrypted_password,
                username=account.username,
                email=account.email,
                website_url=account.website_url,
                category=account.category,
                notes=account.notes,
                favorite=account.favorite,
                archived=account.archived,
                created_at=account.created_at,
                updated_at=account.updated_at,
                id=account.id,
            )

            accounts.append(decrypted_account)

        return accounts


    def get_account(self, account_id: int) -> Account |None:
        """
        Retrieve and decrypted an Account by its ID.
        """

        account = self.database.get_account(account_id)

        if account is None:
            return None

        decrypted_password = self.encryption.decrypt(
            account.password
        )

        return Account(
            id=account.id,
            title=account.title,
            username=account.username,
            email=account.email,
            password=decrypted_password,
            website_url=account.website_url,
            category=account.website_url,
            notes=account.notes,
            favorite=account.favorite,
            archived=account.archived,
            created_at=account.created_at,
            updated_at=account.updated_at,
        )

    
    def update_account(self, account: Account) -> None:
        """
        Update an existing Account.
        """

        existing_account = self.database.get_account(account.id)

        if existing_account is None:
            raise ValueError("Account not found.")

        current_password = self.encryption.decrypt(
            existing_account.password
        )

        if account.password != current_password:
            encrypted_password = self.encryption.encrypt(
                account.password
            )
        else:
            encrypted_password = existing_account.password

        updated_account = Account(
            id=account.id,
            title=account.title,
            username=account.username,
            email=account.email,
            password=encrypted_password,
            website_url=account.website_url,
            category=account.category,
            notes=account.notes,
            favorite=account.favorite,
            archived=account.archived,
            created_at=existing_account.created_at,
            updated_at=account.updated_at,
        )

        self.database.update_account(updated_account)


    def delete_account(self, account_id: int) -> None:
        """
        Delete an existing Account from the vault.
        """

        account = self.database.get_account(account_id)

        if account is None:
            raise ValueError("Account not found.")

        self.database.delete_account(account_id)