from src.models.account import Account


class SearchService:
    """
    Responsible for searching and filtering accounts.
    """

    SEARCHABLE_FIELDS = (
        "title",
        "username",
        "email",
        "website_url",
        "category",
        "notes",
    )

    @staticmethod
    def search(
        accounts: list[Account],
        query: str,
    ) -> list[Account]:
        """
        Search accounts using multiple account fields.
        """

        query = query.strip().lower()

        if not query:
            return accounts

        results = []

        for account in accounts:
            for field in SearchService.SEARCHABLE_FIELDS:
                value = getattr(account, field)

                if value is not None and query in value.lower():
                    results.append(account)
                    break

        return results


    def _handle_search(self, event=None):
        query = self.search_entry.get()

        accounts = self.application.vault.get_accounts()

        results = SearchService.search(
            accounts,
            query,
        )

        self._display_accounts(results)