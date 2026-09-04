import customtkinter as ctk

from src.models.account import Account


class AccountItem(ctk.CTkFrame):
    """
    UI component responsible for displaying a single account.
    """

    def __init__(
        self,
        master,
        account: Account,
        on_click=None,
    ):
        super().__init__(
            master,
            corner_radius=10,
        )

        self.account = account
        self.on_click = on_click

        self._build_ui()

    def _build_ui(self):
        self.grid_columnconfigure(0, weight=1)

        self.title_label = ctk.CTkLabel(
            self,
            text=self.account.title,
            font=ctk.CTkFont(
                size=16,
                weight="bold",
            ),
            anchor="w",
        )

        self.title_label.grid(
            row=0,
            column=0,
            sticky="w",
            padx=15,
            pady=(12, 2),
        )

        username = self.account.username or ""

        self.username_label = ctk.CTkLabel(
            self,
            text=username,
            anchor="w",
        )

        self.username_label.grid(
            row=1,
            column=0,
            sticky="w",
            padx=15,
            pady=(0, 12),
        )

        self.bind("<Button-1>", self._handle_click)
        self.title_label.bind("<Button-1>", self._handle_click)
        self.username_label.bind("<Button-1>", self._handle_click)

    def _handle_click(self, event=None):
        if self.on_click is not None:
            self.on_click(self.account)