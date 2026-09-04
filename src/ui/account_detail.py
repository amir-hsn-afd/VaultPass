import customtkinter as ctk
from tkinter import messagebox

from src.services.url_service import URLService
from src.services.browser_service import BrowserService


class AccountDetailWindow(ctk.CTkFrame):
    """
    Display details of a selected account.
    """

    def __init__(self, master, application, account):
        super().__init__(master)

        self.application = application
        self.account = account
        self.password_visible = False

        self._build_ui()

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
            text=self.account.title,
            font=ctk.CTkFont(
                size=30,
                weight="bold",
            ),
        )

        self.title_label.grid(
            row=0,
            column=0,
            pady=(10, 30),
        )

        self._build_username()
        self._build_password()
        self._build_website()
        self._build_actions()

    def _build_username(self):
        username_label = ctk.CTkLabel(
            self.container,
            text="Username",
            anchor="w",
        )

        username_label.grid(
            row=1,
            column=0,
            sticky="w",
            pady=(0, 5),
        )

        username_frame = ctk.CTkFrame(
            self.container,
            fg_color="transparent",
        )

        username_frame.grid(
            row=2,
            column=0,
            sticky="ew",
            pady=(0, 20),
        )

        username_frame.grid_columnconfigure(0, weight=1)

        self.username_entry = ctk.CTkEntry(
            username_frame,
            width=300,
        )

        self.username_entry.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(0, 10),
        )

        self.username_entry.insert(
            0,
            self.account.username,
        )

        self.username_entry.configure(
            state="readonly",
        )

        self.username_copy_button = ctk.CTkButton(
            username_frame,
            text="Copy",
            width=80,
            command=self._copy_username,
        )

        self.username_copy_button.grid(
            row=0,
            column=1,
        )

    def _build_password(self):
        password_label = ctk.CTkLabel(
            self.container,
            text="Password",
            anchor="w",
        )

        password_label.grid(
            row=3,
            column=0,
            sticky="w",
            pady=(0, 5),
        )

        password_frame = ctk.CTkFrame(
            self.container,
            fg_color="transparent",
        )

        password_frame.grid(
            row=4,
            column=0,
            sticky="ew",
            pady=(0, 20),
        )

        password_frame.grid_columnconfigure(0, weight=1)

        self.password_entry = ctk.CTkEntry(
            password_frame,
            show="•",
        )

        self.password_entry.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(0, 10),
        )

        self.password_entry.insert(
            0,
            self.account.password,
        )

        self.password_entry.configure(
            state="readonly",
        )

        self.password_visibility_button = ctk.CTkButton(
            password_frame,
            text="Show",
            width=80,
            command=self._toggle_password_visibility,
        )

        self.password_visibility_button.grid(
            row=0,
            column=1,
            padx=(0, 10),
        )

        self.password_copy_button = ctk.CTkButton(
            password_frame,
            text="Copy",
            width=80,
            command=self._copy_password,
        )

        self.password_copy_button.grid(
            row=0,
            column=2,
        )

    def _build_website(self):
        website_label = ctk.CTkLabel(
            self.container,
            text="Website",
            anchor="w",
        )

        website_label.grid(
            row=5,
            column=0,
         sticky="w",
            pady=(0, 5),
        )

        website_frame = ctk.CTkFrame(
            self.container,
            fg_color="transparent",
        )

        website_frame.grid(
            row=6,
            column=0,
            sticky="ew",
            pady=(0, 30),
        )

        website_frame.grid_columnconfigure(0, weight=1)

        if URLService.is_url(self.account.website_url):
            self.website_button = ctk.CTkButton(
                website_frame,
                text=self.account.website_url,
                anchor="w",
                fg_color="transparent",
                hover_color=("gray86", "gray20"),
                text_color=("blue", "lightblue"),
                command=self._open_website,
            )

            self.website_button.grid(
                row=0,
                column=0,
                sticky="ew",
                padx=(0, 10),
            )

        else:
            self.website_entry = ctk.CTkEntry(
                website_frame,
            )

            self.website_entry.grid(
                row=0,
                column=0,
                sticky="ew",
                padx=(0, 10),
            )

            self.website_entry.insert(
                0,
                self.account.website_url or "",
            )

            self.website_entry.configure(
                state="readonly",
            )

        self.website_copy_button = ctk.CTkButton(
            website_frame,
            text="Copy",
            width=80,
            command=self._copy_website,
        )

        self.website_copy_button.grid(
            row=0,
            column=1,
        )

    def _build_actions(self):
        self.action_frame = ctk.CTkFrame(
            self.container,
            fg_color="transparent",
        )

        self.action_frame.grid(
            row=7,
            column=0,
        )

        self.edit_button = ctk.CTkButton(
            self.action_frame,
            text="Edit",
            width=120,
            command=self._edit_account,
        )

        self.edit_button.pack(
            side="left",
            padx=5,
        )

        self.delete_button = ctk.CTkButton(
            self.action_frame,
            text="Delete",
            width=120,
            command=self._delete_account,
        )

        self.delete_button.pack(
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

    def _toggle_password_visibility(self):
        self.password_visible = not self.password_visible

        if self.password_visible:
            self.password_entry.configure(
                show="",
            )

            self.password_visibility_button.configure(
                text="Hide",
            )
        else:
            self.password_entry.configure(
                show="•",
            )

            self.password_visibility_button.configure(
                text="Show",
            )

    def _copy_to_clipboard(self, value, button):
        clear_after_seconds = self.application.settings.get(
            "clipboard_clear_seconds"
        )

        self.application.clipboard.copy(
            value,
            clear_after_seconds=clear_after_seconds,
        )

        original_text = button.cget("text")

        button.configure(
            text="Copied!",
        )

        self.after(
            1200,
            lambda: button.configure(
                text=original_text,
            ),
        )

    def _copy_username(self):
        self._copy_to_clipboard(
            self.account.username or "",
            self.username_copy_button,
        )

    def _copy_password(self):
        self._copy_to_clipboard(
            self.account.password or "",
            self.password_copy_button,
        )

    def _copy_website(self):
        self._copy_to_clipboard(
            self.account.website_url or "",
            self.website_copy_button,
        )

    def _open_website(self):
        BrowserService.open(
            self.account.website_url
        )

    def _go_back(self):
        from src.ui.main_window import MainWindow

        self.master.show_frame(MainWindow)

    def _edit_account(self):
        from src.ui.account_dialog import AccountDialog

        AccountDialog(
            self,
            self.application,
            self._on_account_updated,
            account=self.account,
        )

    def _on_account_updated(self):
        from src.ui.main_window import MainWindow

        self.master.show_frame(MainWindow)

    def _delete_account(self):
        confirmed = messagebox.askyesno(
            "Delete Account",
            f'Are you sure you want to delete "{self.account.title}"?',
            parent=self,
        )

        if not confirmed:
            return

        try:
            self.application.vault.delete_account(
                self.account.id
            )

        except Exception:
            messagebox.showerror(
                "Delete Account",
                "Failed to delete account.",
                parent=self,
            )
            return

        from src.ui.main_window import MainWindow

        self.master.show_frame(MainWindow)