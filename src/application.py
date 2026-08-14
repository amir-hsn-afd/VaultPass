from src.database.database_manager import DatabaseManager


class Application:
    """
    Main application coordinator.
    """


    def __init__(self):
        self.databse = DatabaseManager()


    def run(self):
        security = self.databse.get_security()

        if security is None:
            self._first_run()
        else:
            self._login(security)


    def _first_run(self):
        print("First run: Vault is not initialized.")


    def _login(self, security):
        print("Login: Vault is already initialized.")

