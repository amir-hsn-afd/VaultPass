import customtkinter as ctk


class SettingsDialog(ctk.CTkFrame):
    """
    Display and manage VaultPass application settings.
    """

    def __init__(self, master, application):
        super().__init__(master)

        self.application = application

        self._build_ui()
        self._load_settings()

    def _build_ui(self):
        self.grid_columnconfigure(0, weight=1)

        self.container = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        self.container.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=40,
            pady=30,
        )

        self.container.grid_columnconfigure(0, weight=1)

        self.title_label = ctk.CTkLabel(
            self.container,
            text="Settings",
            font=ctk.CTkFont(
                size=30,
                weight="bold",
            ),
        )

        self.title_label.grid(
            row=0,
            column=0,
            sticky="w",
            pady=(10, 30),
        )

        self._build_password_generator_settings()
        self._build_clipboard_settings()
        self._build_actions()

    def _build_password_generator_settings(self):
        self.password_section = ctk.CTkFrame(
            self.container,
        )

        self.password_section.grid(
            row=1,
            column=0,
            sticky="ew",
            pady=(0, 20),
        )

        self.password_section.grid_columnconfigure(
            0,
            weight=1,
        )

        section_title = ctk.CTkLabel(
            self.password_section,
            text="Password Generator",
            font=ctk.CTkFont(
                size=20,
                weight="bold",
            ),
        )

        section_title.grid(
            row=0,
            column=0,
            sticky="w",
            padx=20,
            pady=(20, 15),
        )

        length_label = ctk.CTkLabel(
            self.password_section,
            text="Password Length",
        )

        length_label.grid(
            row=1,
            column=0,
            sticky="w",
            padx=20,
            pady=(0, 5),
        )

        self.password_length_entry = ctk.CTkEntry(
            self.password_section,
            width=120,
        )

        self.password_length_entry.grid(
            row=2,
            column=0,
            sticky="w",
            padx=20,
            pady=(0, 15),
        )

        self.uppercase_var = ctk.BooleanVar()
        self.lowercase_var = ctk.BooleanVar()
        self.digits_var = ctk.BooleanVar()
        self.symbols_var = ctk.BooleanVar()

        self.uppercase_checkbox = ctk.CTkCheckBox(
            self.password_section,
            text="Uppercase",
            variable=self.uppercase_var,
        )

        self.uppercase_checkbox.grid(
            row=3,
            column=0,
            sticky="w",
            padx=20,
            pady=5,
        )

        self.lowercase_checkbox = ctk.CTkCheckBox(
            self.password_section,
            text="Lowercase",
            variable=self.lowercase_var,
        )

        self.lowercase_checkbox.grid(
            row=4,
            column=0,
            sticky="w",
            padx=20,
            pady=5,
        )

        self.digits_checkbox = ctk.CTkCheckBox(
            self.password_section,
            text="Digits",
            variable=self.digits_var,
        )

        self.digits_checkbox.grid(
            row=5,
            column=0,
            sticky="w",
            padx=20,
            pady=5,
        )

        self.symbols_checkbox = ctk.CTkCheckBox(
            self.password_section,
            text="Symbols",
            variable=self.symbols_var,
        )

        self.symbols_checkbox.grid(
            row=6,
            column=0,
            sticky="w",
            padx=20,
            pady=(5, 20),
        )

    def _build_clipboard_settings(self):
        self.clipboard_section = ctk.CTkFrame(
            self.container,
        )

        self.clipboard_section.grid(
            row=2,
            column=0,
            sticky="ew",
            pady=(0, 20),
        )

        self.clipboard_section.grid_columnconfigure(
            0,
            weight=1,
        )

        section_title = ctk.CTkLabel(
            self.clipboard_section,
            text="Clipboard",
            font=ctk.CTkFont(
                size=20,
                weight="bold",
            ),
        )

        section_title.grid(
            row=0,
            column=0,
            sticky="w",
            padx=20,
            pady=(20, 15),
        )

        clear_label = ctk.CTkLabel(
            self.clipboard_section,
            text="Clear clipboard after (seconds)",
        )

        clear_label.grid(
            row=1,
            column=0,
            sticky="w",
            padx=20,
            pady=(0, 5),
        )

        self.clipboard_clear_entry = ctk.CTkEntry(
            self.clipboard_section,
            width=120,
        )

        self.clipboard_clear_entry.grid(
            row=2,
            column=0,
            sticky="w",
            padx=20,
            pady=(0, 20),
        )

    def _build_actions(self):
        self.action_frame = ctk.CTkFrame(
            self.container,
            fg_color="transparent",
        )

        self.action_frame.grid(
            row=3,
            column=0,
            pady=(10, 0),
        )

        self.save_button = ctk.CTkButton(
            self.action_frame,
            text="Save",
            width=120,
            command=self._save_settings,
        )

        self.save_button.pack(
            side="left",
            padx=5,
        )

        self.back_button = ctk.CTkButton(
            self.action_frame,
            text="Back",
            width=120,
            command=self._go_back,
        )

        self.back_button.pack(
            side="left",
            padx=5,
        )

    def _load_settings(self):
        settings = self.application.settings

        self.password_length_entry.insert(
            0,
            str(settings.get("password_length")),
        )

        self.uppercase_var.set(
            settings.get("use_uppercase")
        )

        self.lowercase_var.set(
            settings.get("use_lowercase")
        )

        self.digits_var.set(
            settings.get("use_digits")
        )

        self.symbols_var.set(
            settings.get("use_symbols")
        )

        self.clipboard_clear_entry.insert(
            0,
            str(settings.get("clipboard_clear_seconds")),
        )

    def _save_settings(self):
        try:
            password_length = int(
                self.password_length_entry.get()
            )

            clipboard_clear_seconds = int(
                self.clipboard_clear_entry.get()
            )

            self.application.settings.set(
                "password_length",
                password_length,
            )

            self.application.settings.set(
                "use_uppercase",
                self.uppercase_var.get(),
            )

            self.application.settings.set(
                "use_lowercase",
                self.lowercase_var.get(),
            )

            self.application.settings.set(
                "use_digits",
                self.digits_var.get(),
            )

            self.application.settings.set(
                "use_symbols",
                self.symbols_var.get(),
            )

            self.application.settings.set(
                "clipboard_clear_seconds",
                clipboard_clear_seconds,
            )

        except (ValueError, TypeError):
            return

        self._go_back()

    def _go_back(self):
        from src.ui.main_window import MainWindow

        self.master.show_frame(MainWindow)