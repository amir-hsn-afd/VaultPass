from dataclasses import dataclass


@dataclass
class Security:
    """
    Represents the security configuration of a VaultPass vault.
    """

    password_hash: bytes
    password_salt: bytes
    encryption_salt: bytes
    created_at: str
    id: int | None = None
    