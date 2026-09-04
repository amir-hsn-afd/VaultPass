import customtkinter as ctk

from datetime import datetime

from src.models.account import Account
from src.services.password_generator import PasswordGenerator


class AccountDialog(ctk.CTkToplevel):
    """
    Dialog for creating a new VaultPass account.
    """

    def __init__(self, master, application, on_saved, account=None):
        super().__init__(master)

        self.application = application
        self.on_saved = on_saved
        self.account = account
        self.is_edit_mode = account is not None

        self.password_generator = PasswordGenerator()

        if self.is_edit_mode:
            self.title("Edit Account")
        else:
            self.title("Add Account")

        self.geometry("500x650")
        self.resizable(False, False)

        self.transient(master)
        self.grab_set()

        self._build_ui()

        if self.is_edit_mode:
            self._load_account()


    def _build_ui(self):
        container = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        container.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=25,
        )

        title_label = ctk.CTkLabel(
            container,
            text="Edit Account" if self.is_edit_mode else "Add Account",
            font=ctk.CTkFont(
                size=26,
                weight="bold",
            ),
        )

        title_label.pack(
            pady=(0, 25),
        )

        self.title_entry = ctk.CTkEntry(
            container,
            placeholder_text="Title",
            width=400,
        )

        self.title_entry.pack(
            pady=8,
        )

        self.username_entry = ctk.CTkEntry(
            container,
            placeholder_text="Username",
            width=400,
        )

        self.username_entry.pack(
            pady=8,
        )

        password_frame = ctk.CTkFrame(
            container,
            fg_color="transparent",
        )

        password_frame.pack(
            fill="x",
            pady=8,
        )

        self.password_entry = ctk.CTkEntry(
            password_frame,
            placeholder_text="Password",
            show="*",
        )

        self.password_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 8),
        )

        self.generate_button = ctk.CTkButton(
            password_frame,
            text="Generate",
            width=90,
            command=self._generate_password,
        )

        self.generate_button.pack(
            side="right",
        )

        self.website_entry = ctk.CTkEntry(
            container,
            placeholder_text="Website URL",
            width=400,
        )

        self.website_entry.pack(
            pady=8,
        )

        self.category_entry = ctk.CTkEntry(
            container,
            placeholder_text="Category",
            width=400,
        )

        self.category_entry.pack(
            pady=8,
        )

        self.notes_textbox = ctk.CTkTextbox(
            container,
            width=400,
            height=100,
        )

        self.notes_textbox.pack(
            pady=8,
        )

        self.favorite_var = ctk.BooleanVar(
            value=False
        )

        self.favorite_checkbox = ctk.CTkCheckBox(
            container,
            text="Favorite",
            variable=self.favorite_var,
        )

        self.favorite_checkbox.pack(
            anchor="w",
            pady=(10, 5),
        )

        self.archived_var = ctk.BooleanVar(
            value=False
        )

        self.archived_checkbox = ctk.CTkCheckBox(
            container,
            text="Archived",
            variable=self.archived_var,
        )

        self.archived_checkbox.pack(
            anchor="w",
            pady=5,
        )

        self.error_label = ctk.CTkLabel(
            container,
            text="",
        )

        self.error_label.pack(
            pady=8,
        )

        self.save_button = ctk.CTkButton(
            container,
            text="Update Account" if self.is_edit_mode else "Save Account",
            width=400,
            command=self._save_account,
        )

        self.save_button.pack(
            pady=(5, 8),
        )

        self.cancel_button = ctk.CTkButton(
            container,
            text="Cancel",
            width=400,
            fg_color="transparent",
            border_width=1,
            command=self.destroy,
        )

        self.cancel_button.pack()


    def _load_account(self):
        self.title_entry.insert(
            0,
            self.account.title,
        )

        self.username_entry.insert(
            0,
            self.account.username or "",
        )

        self.password_entry.insert(
            0,
            self.account.password or "",
        )

        self.website_entry.insert(
            0,
            self.account.website_url or "",
        )

        self.category_entry.insert(
            0,
            self.account.category or "",
        )

        self.notes_textbox.insert(
            "1.0",
            self.account.notes or "",
        )

        self.favorite_var.set(
            self.account.favorite
        )

        self.archived_var.set(
            self.account.archived
        )


    def _generate_password(self):
        settings = self.application.settings

        password = self.password_generator.generate(
            length=settings.get("password_length"),
            use_uppercase=settings.get("use_uppercase"),
            use_lowercase=settings.get("use_lowercase"),
            use_digits=settings.get("use_digits"),
            use_symbols=settings.get("use_symbols"),
        )

        self.password_entry.delete(
            0,
            "end",
        )

        self.password_entry.insert(
            0,
            password,
        )


    def _save_account(self):
        title = self.title_entry.get().strip()
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        website_url = self.website_entry.get().strip()
        category = self.category_entry.get().strip()
        notes = self.notes_textbox.get(
            "1.0",
            "end",
        ).strip()

        favorite = self.favorite_var.get()
        archived = self.archived_var.get()

        if not title:
            self.error_label.configure(
                text="Please enter an account title."
            )
            return

        if not password:
            self.error_label.configure(
                text="Please enter a password."
            )
            return

        if self.is_edit_mode:
            account = Account(
                id=self.account.id,
                title=title,
                username=username,
                password=password,
                email=self.account.email,
                website_url=website_url,
                category=category,
                notes=notes,
                favorite=favorite,
                archived=archived,
                created_at=self.account.created_at,
                updated_at=datetime.now().isoformat(),
            )
        else:
            account = Account(
                title=title,
                username=username,
                password=password,
                email="",
                website_url=website_url,
                category=category,
                notes=notes,
                favorite=favorite,
                archived=archived,
                created_at=datetime.now().isoformat(),
            )

        try:
            if self.is_edit_mode:
                self.application.vault.update_account(account)
            else:
                self.application.vault.create_account(account)

        except Exception:
            self.error_label.configure(
                text=(
                    "Failed to update account."
                    if self.is_edit_mode
                    else "Failed to save account."
                )
            )
            return

        self.on_saved()
        self.destroy()