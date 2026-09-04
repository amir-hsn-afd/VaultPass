import customtkinter as ctk


class LoginWindow(ctk.CTkFrame):
    """
    Window responsible for unlocking the VaultPass vault.
    """

    def __init__(self, master, application):
        super().__init__(master)

        self.application = application

        self._build_ui()

    def _build_ui(self):
        self.title_label = ctk.CTkLabel(
            self,
            text="VaultPass",
            font=ctk.CTkFont(size=24, weight="bold"),
        )
        self.title_label.pack(pady=(40, 10))

        self.subtitle_label = ctk.CTkLabel(
            self,
            text="Unlock your vault",
        )
        self.subtitle_label.pack(pady=(0, 20))

        self.password_entry = ctk.CTkEntry(
            self,
            placeholder_text="Master Password",
            show="*",
            width=280,
        )
        self.password_entry.pack(pady=10)

        self.unlock_button = ctk.CTkButton(
            self,
            text="Unlock",
            command=self._handle_login,
            width=280,
        )
        self.unlock_button.pack(pady=15)

        self.error_label = ctk.CTkLabel(
            self,
            text="",
        )
        self.error_label.pack(pady=5)

    def _handle_login(self):
        password = self.password_entry.get()

        if not password:
            self.error_label.configure(
                text="Please enter your master password."
            )
            return

        success = self.application.login(password)

        if success:
            from src.ui.main_window import MainWindow

            self.master.show_frame(MainWindow)

        else:
            self.error_label.configure(
                text="Invalid master password."
            )