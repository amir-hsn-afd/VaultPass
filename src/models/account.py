from dataclasses import dataclass


@dataclass
class Account:
    """
    Represents a stored account in VaultPass.
    """

    title: str
    password: str

    username: str | None = None
    email: str | None = None
    website_url: str | None = None
    category: str | None = None
    notes: str | None = None

    favorite: bool = False
    archived: bool = False

    created_at: str = ""
    updated_at: str = ""

    id: int | None = None