from getpass import getpass
from datetime import datetime

from src.database.database_manager import DatabaseManager
from src.services.authentication_service import AuthenticationService
from src.services.encryption_service import EncryptionService
from src.models.security import Security


class Application:
    """
    Main application coordinator.
    """


    def __init__(self):
        self.database = DatabaseManager()
        self.authentication = AuthenticationService()
        self.encryption = None


    def run(self):
        security = self.database.get_security()

        if security is None:
            self._first_run()
        else:
            self._login(security)


    def _first_run(self):
        print("Vault is not initialized.")
        print("VaultPass first run")
        print("Create your master password.")

        password = getpass("Enter password: ")

        password_salt = self.authentication.generate_salt()

        password_hash = self.authentication.hash_password(
        password,
        password_salt,
        )

        encryption_salt = EncryptionService.generate_salt()

        security = Security(
            password_hash=password_hash,
            password_salt=password_salt,
            encryption_salt=encryption_salt,
            created_at=datetime.now().isoformat(),
        )

        self.database.create_security(security)

        print("Vault initialized successfully.")


    def _login(self, security):
        print('vault is initialize.')

        password = getpass('Enter password: ')

        is_valid = self.authentication.verify_password(
            password,
            security.password_hash,
            security.password_salt,
        )

        if is_valid:
            print('login is successful')

            key = EncryptionService.derive_key(
                password,
                security.encryption_salt,
            )

            self.encryption = EncryptionService(key)

            print("Vault unlocked.")
        else:
            print("Invalid master password.")

