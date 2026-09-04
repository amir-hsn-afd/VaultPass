import pytest

from src.services.encryption_service import (
    EncryptionError,
    EncryptionService,
)


def test_generate_salt():
    salt = EncryptionService.generate_salt()

    assert isinstance(salt, bytes)
    assert len(salt) == 16


def test_generate_salt_generates_different_values():
    salt1 = EncryptionService.generate_salt()
    salt2 = EncryptionService.generate_salt()

    assert salt1 != salt2


def test_derive_key_is_deterministic():
    password = "MyMasterPassword"
    salt = EncryptionService.generate_salt()

    key1 = EncryptionService.derive_key(password, salt)
    key2 = EncryptionService.derive_key(password, salt)

    assert key1 == key2


def test_derive_key_changes_with_password():
    salt = EncryptionService.generate_salt()

    key1 = EncryptionService.derive_key("password1", salt)
    key2 = EncryptionService.derive_key("password2", salt)

    assert key1 != key2


def test_encrypt_returns_ciphertext():
    password = "MyMasterPassword"
    salt = EncryptionService.generate_salt()
    key = EncryptionService.derive_key(password, salt)

    service = EncryptionService(key)

    plaintext = "My secret password"
    ciphertext = service.encrypt(plaintext)

    assert isinstance(ciphertext, str)
    assert ciphertext != plaintext


def test_encrypt_decrypt_round_trip():
    password = "MyMasterPassword"
    salt = EncryptionService.generate_salt()
    key = EncryptionService.derive_key(password, salt)

    service = EncryptionService(key)

    plaintext = "My secret password"

    ciphertext = service.encrypt(plaintext)
    decrypted = service.decrypt(ciphertext)

    assert decrypted == plaintext


def test_encrypt_produces_different_ciphertexts():
    password = "MyMasterPassword"
    salt = EncryptionService.generate_salt()
    key = EncryptionService.derive_key(password, salt)

    service = EncryptionService(key)

    plaintext = "My secret password"

    ciphertext1 = service.encrypt(plaintext)
    ciphertext2 = service.encrypt(plaintext)

    assert ciphertext1 != ciphertext2


def test_decrypt_invalid_ciphertext():
    password = "MyMasterPassword"
    salt = EncryptionService.generate_salt()
    key = EncryptionService.derive_key(password, salt)

    service = EncryptionService(key)

    with pytest.raises(EncryptionError):
        service.decrypt("invalid-ciphertext")


def test_decrypt_with_wrong_key():
    password1 = "MasterPassword1"
    password2 = "MasterPassword2"

    salt1 = EncryptionService.generate_salt()
    salt2 = EncryptionService.generate_salt()

    key1 = EncryptionService.derive_key(password1, salt1)
    key2 = EncryptionService.derive_key(password2, salt2)

    service1 = EncryptionService(key1)
    service2 = EncryptionService(key2)

    ciphertext = service1.encrypt("My secret password")

    with pytest.raises(EncryptionError):
        service2.decrypt(ciphertext)