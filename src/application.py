from getpass import getpass
from datetime import datetime


from src.database.database_manager import DatabaseManager
from src.services.authentication_service import AuthenticationService
from src.services.encryption_service import EncryptionService
from src.models.security import Security
from src.services.settings_manager import SettingsManager
from src.services.vault_service import VaultService
from src.ui.app import VaultPassApp
from src.ui.first_run_window import FirstRunWindow
from src.ui.login_window import LoginWindow
from src.ui.main_window import MainWindow
from src.services.clipboard_service import ClipboardService


class Application:
    """
    Main application coordinator.
    """


    def __init__(self):
        self.database = DatabaseManager()
        self.authentication = AuthenticationService()

        settings_path = self.database.data_dir / "settings.json"
        self.settings = SettingsManager(settings_path)

        self.encryption = None
        self.vault = None
        self.clipboard = None


    def run(self):
        self.ui = VaultPassApp(self)
        
        self.clipboard = ClipboardService(self.ui)

        security = self.database.get_security()

        if security is None:
            self.ui.show_frame(FirstRunWindow)
        else:
            self.ui.show_frame(LoginWindow)

        self.ui.mainloop()


    def create_vault(self, password: str) -> None:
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

        key = EncryptionService.derive_key(
            password,
            encryption_salt,
        )

        self.encryption = EncryptionService(key)

        self.vault = VaultService(
            database=self.database,
            encryption=self.encryption,
        )

        self.ui.show_frame(MainWindow)


    def login(self, password: str) -> bool:
        """
        Authenticate the user and unlock the vault.
        """

        security = self.database.get_security()

        if security is None:
            return False

        is_valid = self.authentication.verify_password(
            password,
            security.password_hash,
            security.password_salt,
        )

        if not is_valid:
            return False

        key = EncryptionService.derive_key(
            password,
            security.encryption_salt,
        )

        self.encryption = EncryptionService(key)

        self.vault = VaultService(
            database=self.database,
            encryption=self.encryption,
        )

        return True

