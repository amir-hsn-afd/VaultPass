
from src.services.password_strength_service import PasswordStrengthService

import customtkinter as ctk


class FirstRunWindow(ctk.CTkFrame):
    """
    Window responsible for initializing a new VaultPass vault.
    """

    def __init__(self, master, application):
        super().__init__(master)

        self.application = application

        self._build_ui()

    def _build_ui(self):
        self.container = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )
        self.container.pack(
            expand=True,
        )

        self.title_label = ctk.CTkLabel(
            self.container,
            text="VaultPass",
            font=ctk.CTkFont(
                size=30,
                weight="bold",
            ),
        )
        self.title_label.pack(
            pady=(20, 8),
        )

        self.subtitle_label = ctk.CTkLabel(
            self.container,
            text="Create your vault",
            font=ctk.CTkFont(
                size=16,
            ),
        )
        self.subtitle_label.pack(
            pady=(0, 8),
        )

        self.description_label = ctk.CTkLabel(
            self.container,
            text="Set a master password to protect your vault.",
        )
        self.description_label.pack(
            pady=(0, 25),
        )

        self.password_var = ctk.StringVar()
        
        self.password_entry = ctk.CTkEntry(
            self.container,
            placeholder_text="Master Password",
            show="*",
            width=320,
            textvariable=self.password_var,
        )
        self.password_entry.pack(
            pady=8,
        )

        self.password_var.trace_add(
            'write',
            self._update_password_strength,
        )

        self.strength_label = ctk.CTkLabel(
            self.container,
            text=''
            )
        self.strength_label.pack(
            pady=(0, 8),
        )

        self.confirm_password_entry = ctk.CTkEntry(
            self.container,
            placeholder_text="Confirm Master Password",
            show="*",
            width=320,
        )
        self.confirm_password_entry.pack(
            pady=8,
        )

        self.create_button = ctk.CTkButton(
            self.container,
            text="Create Vault",
            command=self._handle_create_vault,
            width=320,
        )
        self.create_button.pack(
            pady=(18, 10),
        )

        self.error_label = ctk.CTkLabel(
            self.container,
            text="",
        )
        self.error_label.pack(
            pady=5,
        )

    def _handle_create_vault(self):
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()

        if not password:
            self.error_label.configure(
                text="Please enter a master password."
            )
            return

        if not confirm_password:
            self.error_label.configure(
                text="Please confirm your master password."
            )
            return

        if password != confirm_password:
            self.error_label.configure(
                text="Passwords do not match."
            )
            return

        self.application.create_vault(password)


    def _update_password_strength(self, *args):
        password = self.password_var.get()

        strength, score = PasswordStrengthService.evaluate(
            password
        )

        if not password:
            self.strength_label.configure(
                text=""
            )
            return

        self.strength_label.configure(
            text=f"Password strength: {strength}"
        )