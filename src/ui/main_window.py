import customtkinter as ctk

from src.ui.account_item import AccountItem
from src.ui.account_detail import AccountDetailWindow
from src.ui.account_dialog import AccountDialog
from src.services.search_service import SearchService
from src.ui.settings_dialog import SettingsDialog

class MainWindow(ctk.CTkFrame):
    """
    Main application window for VaultPass.
    """

    def __init__(self, master, application):
        super().__init__(master)

        self.application = application

        self._build_ui()


    def _build_ui(self):
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_sidebar()
        self._build_content()


    def _build_sidebar(self):
        self.sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0,
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew",
        )

        self.sidebar.grid_propagate(False)

        self.sidebar_title = ctk.CTkLabel(
            self.sidebar,
            text="VaultPass",
            font=ctk.CTkFont(
                size=24,
                weight="bold",
            ),
        )

        self.sidebar_title.pack(
            pady=(30, 30),
        )

        self.all_accounts_button = ctk.CTkButton(
            self.sidebar,
            text="All Accounts",
            command=self._show_all_accounts,
        )

        self.all_accounts_button.pack(
            padx=20,
            pady=8,
            fill="x",
        )

        self.favorites_button = ctk.CTkButton(
            self.sidebar,
            text="Favorites",
            command=self._show_favorites,
        )

        self.favorites_button.pack(
            padx=20,
            pady=8,
            fill="x",
        )

        self.archived_button = ctk.CTkButton(
            self.sidebar,
            text="Archived",
            command=self._show_archived,
        )

        self.archived_button.pack(
            padx=20,
            pady=8,
            fill="x",
        )

        self.settings_button = ctk.CTkButton(
        self.sidebar,
        text="Settings",
        command=self._open_settings,
        )

        self.settings_button.pack(
        padx=20,
        pady=8,
        fill="x",
        )

    def _build_content(self):
        self.content = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        self.content.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=20,
            pady=20,
        )

        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(1, weight=1)

        self._build_top_bar()
        self._build_account_list()


    def _build_top_bar(self):
        self.top_bar = ctk.CTkFrame(
            self.content,
            fg_color="transparent",
        )

        self.top_bar.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(0, 20),
        )

        self.page_title = ctk.CTkLabel(
            self.top_bar,
            text="All Accounts",
            font=ctk.CTkFont(
            size=26,
            weight="bold",
            ),
        )

        self.page_title.pack(
            side="left",
        )

        self.search_entry = ctk.CTkEntry(
            self.top_bar,
            placeholder_text="Search accounts...",
            width=220,
        )

        self.search_entry.pack(
            side="right",
            padx=(10, 0),
        )

        self.search_entry.bind(
            "<KeyRelease>",
            self._handle_search,
        )

        self.add_button = ctk.CTkButton(
            self.top_bar,
            text="+ Add Account",
            command=self._add_account,
            width=130,
        )

        self.add_button.pack(
            side="right",
        )


    def _build_account_list(self):
        self.account_list = ctk.CTkScrollableFrame(
            self.content,
        )

        self.account_list.grid(
            row=1,
            column=0,
            sticky="nsew",
        )

        self._load_accounts()


    def _handle_search(self, event=None):
        query = self.search_entry.get()

        accounts = self.application.vault.get_accounts()

        results = SearchService.search(
            accounts,
            query,
        )

        self._display_accounts(results)


    def _show_all_accounts(self):
        self.page_title.configure(
            text="All Accounts"
        )


    def _show_favorites(self):
        self.page_title.configure(
            text="Favorites"
        )


    def _show_archived(self):
        self.page_title.configure(
            text="Archived"
        )


    def _add_account(self):
        AccountDialog(
            self,
            self.application,
            on_saved=self._load_accounts,
        )


    def _load_accounts(self):
        accounts = self.application.vault.get_accounts()

        self._display_accounts(accounts)


    def _display_accounts(self, accounts):
        for widget in self.account_list.winfo_children():
            widget.destroy()

        for account in accounts:
            account_item = AccountItem(
                self.account_list,
                account,
                on_click=self._open_account,
            )

            account_item.pack(
                fill="x",
                padx=10,
                pady=5,
            )


    def _open_account(self, account):
        self.master.show_frame(
        AccountDetailWindow,
        account=account,
    )
        
    def _open_settings(self):
        self.master.show_frame(SettingsDialog)
