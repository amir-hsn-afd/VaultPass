import pytest
from unittest.mock import Mock

from src.models.account import Account
from src.services.vault_service import VaultService


def test_create_account_encrypts_password():
    database = Mock()
    encryption = Mock()

    encryption.encrypt.return_value = "encrypted-password"

    vault = VaultService(database, encryption)

    account = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="my-secret-password",
        website_url="https://github.com",
        category="Development",
        notes="Test account",
        favorite=False,
        archived=False,
    )

    vault.create_account(account)

    encryption.encrypt.assert_called_once_with("my-secret-password")

    database.create_account.assert_called_once()

    saved_account = database.create_account.call_args.args[0]

    assert saved_account.password == "encrypted-password"


def test_get_accounts_decrypts_password():
    database = Mock()
    encryption = Mock()

    encryption.decrypt.return_value = "my-secret-password"

    encrypted_account = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="encrypted-password",
        website_url="https://github.com",
        category="Development",
        notes="Test account",
        favorite=False,
        archived=False,
    )

    database.get_accounts.return_value = [encrypted_account]

    vault = VaultService(database, encryption)

    accounts = vault.get_accounts()

    encryption.decrypt.assert_called_once_with("encrypted-password")

    assert len(accounts) == 1
    assert accounts[0].password == "my-secret-password"
    assert accounts[0].title == "GitHub"
    assert accounts[0].username == "amir"


def test_get_account_decrypts_password():
    database = Mock()
    encryption = Mock()

    encryption.decrypt.return_value = "my-secret-password"

    encrypted_account = Account(
        id=1,
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="encrypted-password",
        website_url="https://github.com",
        category="Development",
        notes="Test account",
        favorite=False,
        archived=False,
    )

    database.get_account.return_value = encrypted_account

    vault = VaultService(database, encryption)

    account = vault.get_account(1)

    database.get_account.assert_called_once_with(1)
    encryption.decrypt.assert_called_once_with("encrypted-password")

    assert account is not None
    assert account.id == 1
    assert account.title == "GitHub"
    assert account.username == "amir"
    assert account.password == "my-secret-password"


def test_get_account_returns_none_when_account_not_found():
    database = Mock()
    encryption = Mock()

    database.get_account.return_value = None

    vault = VaultService(database, encryption)

    account = vault.get_account(999)

    database.get_account.assert_called_once_with(999)

    assert account is None
    encryption.decrypt.assert_not_called()


def test_update_account_encrypts_new_password():
    database = Mock()
    encryption = Mock()

    existing_account = Account(
        id=1,
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="old-encrypted-password",
        website_url="https://github.com",
        category="Development",
        notes="Old notes",
        favorite=False,
        archived=False,
    )

    updated_account = Account(
        id=1,
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="new-secret-password",
        website_url="https://github.com",
        category="Development",
        notes="Updated notes",
        favorite=True,
        archived=False,
    )

    database.get_account.return_value = existing_account

    encryption.decrypt.return_value = "old-secret-password"
    encryption.encrypt.return_value = "new-encrypted-password"

    vault = VaultService(database, encryption)

    vault.update_account(updated_account)

    database.get_account.assert_called_once_with(1)

    encryption.decrypt.assert_called_once_with(
        "old-encrypted-password"
    )

    encryption.encrypt.assert_called_once_with(
        "new-secret-password"
    )

    database.update_account.assert_called_once()

    saved_account = database.update_account.call_args.args[0]

    assert saved_account.id == 1
    assert saved_account.password == "new-encrypted-password"
    assert saved_account.title == "GitHub"
    assert saved_account.notes == "Updated notes"
    assert saved_account.favorite is True


def test_update_account_keeps_existing_encrypted_password():
    database = Mock()
    encryption = Mock()

    existing_account = Account(
        id=1,
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="old-encrypted-password",
        website_url="https://github.com",
        category="Development",
        notes="Old notes",
        favorite=False,
        archived=False,
    )

    updated_account = Account(
        id=1,
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="old-secret-password",
        website_url="https://github.com",
        category="Development",
        notes="Updated notes",
        favorite=True,
        archived=False,
    )

    database.get_account.return_value = existing_account

    encryption.decrypt.return_value = "old-secret-password"

    vault = VaultService(database, encryption)

    vault.update_account(updated_account)

    database.get_account.assert_called_once_with(1)

    encryption.decrypt.assert_called_once_with(
        "old-encrypted-password"
    )

    encryption.encrypt.assert_not_called()

    database.update_account.assert_called_once()

    saved_account = database.update_account.call_args.args[0]

    assert saved_account.password == "old-encrypted-password"
    assert saved_account.notes == "Updated notes"
    assert saved_account.favorite is True


def test_update_account_raises_error_when_account_not_found():
    database = Mock()
    encryption = Mock()

    database.get_account.return_value = None

    account = Account(
        id=999,
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="new-secret-password",
        website_url="https://github.com",
        category="Development",
        notes="Test account",
        favorite=False,
        archived=False,
    )

    vault = VaultService(database, encryption)

    with pytest.raises(ValueError, match="Account not found."):
        vault.update_account(account)

    database.get_account.assert_called_once_with(999)
    encryption.decrypt.assert_not_called()
    encryption.encrypt.assert_not_called()
    database.update_account.assert_not_called()


def test_delete_account():
    database = Mock()
    encryption = Mock()

    existing_account = Account(
        id=1,
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="encrypted-password",
        website_url="https://github.com",
        category="Development",
        notes="Test account",
        favorite=False,
        archived=False,
    )

    database.get_account.return_value = existing_account

    vault = VaultService(database, encryption)

    vault.delete_account(1)

    database.get_account.assert_called_once_with(1)
    database.delete_account.assert_called_once_with(1)


def test_delete_account_raises_error_when_account_not_found():
    database = Mock()
    encryption = Mock()

    database.get_account.return_value = None

    vault = VaultService(database, encryption)

    with pytest.raises(ValueError, match="Account not found."):
        vault.delete_account(999)

    database.get_account.assert_called_once_with(999)
    database.delete_account.assert_not_called()