from src.services.authentication_service import AuthenticationService


def test_generate_salt():
    salt = AuthenticationService.generate_salt()

    assert isinstance(salt, bytes)
    assert len(salt) == 16


def test_generate_salt_generates_different_values():
    salt1 = AuthenticationService.generate_salt()
    salt2 = AuthenticationService.generate_salt()

    assert salt1 != salt2


def test_hash_password_is_deterministic():
    password = "MyMasterPassword"
    salt = AuthenticationService.generate_salt()

    hash1 = AuthenticationService.hash_password(
        password,
        salt,
    )

    hash2 = AuthenticationService.hash_password(
        password,
        salt,
    )

    assert hash1 == hash2


def test_hash_password_changes_with_password():
    salt = AuthenticationService.generate_salt()

    hash1 = AuthenticationService.hash_password(
        "Password1",
        salt,
    )

    hash2 = AuthenticationService.hash_password(
        "Password2",
        salt,
    )

    assert hash1 != hash2


def test_hash_password_changes_with_salt():
    password = "MyMasterPassword"

    salt1 = AuthenticationService.generate_salt()
    salt2 = AuthenticationService.generate_salt()

    hash1 = AuthenticationService.hash_password(
        password,
        salt1,
    )

    hash2 = AuthenticationService.hash_password(
        password,
        salt2,
    )

    assert hash1 != hash2


def test_hash_password_returns_bytes():
    password = "MyMasterPassword"
    salt = AuthenticationService.generate_salt()

    password_hash = AuthenticationService.hash_password(
        password,
        salt,
    )

    assert isinstance(password_hash, bytes)


def test_hash_password_length():
    password = "MyMasterPassword"
    salt = AuthenticationService.generate_salt()

    password_hash = AuthenticationService.hash_password(
        password,
        salt,
    )

    assert len(password_hash) == 32


def test_verify_password_with_correct_password():
    password = "MyMasterPassword"
    salt = AuthenticationService.generate_salt()

    stored_hash = AuthenticationService.hash_password(
        password,
        salt,
    )

    result = AuthenticationService.verify_password(
        password,
        stored_hash,
        salt,
    )

    assert result is True


def test_verify_password_with_incorrect_password():
    password = "MyMasterPassword"
    wrong_password = "WrongPassword"
    salt = AuthenticationService.generate_salt()

    stored_hash = AuthenticationService.hash_password(
        password,
        salt,
    )

    result = AuthenticationService.verify_password(
        wrong_password,
        stored_hash,
        salt,
    )

    assert result is False


def test_verify_password_with_incorrect_salt():
    password = "MyMasterPassword"

    correct_salt = AuthenticationService.generate_salt()
    wrong_salt = AuthenticationService.generate_salt()

    stored_hash = AuthenticationService.hash_password(
        password,
        correct_salt,
    )

    result = AuthenticationService.verify_password(
        password,
        stored_hash,
        wrong_salt,
    )

    assert result is False


def test_verify_password_with_incorrect_hash():
    password = "MyMasterPassword"
    salt = AuthenticationService.generate_salt()

    stored_hash = AuthenticationService.hash_password(
        password,
        salt,
    )

    wrong_hash = AuthenticationService.hash_password(
        "AnotherPassword",
        salt,
    )

    result = AuthenticationService.verify_password(
        password,
        wrong_hash,
        salt,
    )

    assert result is False