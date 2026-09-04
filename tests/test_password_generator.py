import pytest

from src.services.password_generator import PasswordGenerator


def test_generate_password_default_length():
    password = PasswordGenerator.generate()

    assert len(password) == 16


def test_generate_password_custom_length():
    password = PasswordGenerator.generate(
        length=32,
    )

    assert len(password) == 32


def test_generate_password_uppercase_only():
    password = PasswordGenerator.generate(
        length=20,
        use_uppercase=True,
        use_lowercase=False,
        use_digits=False,
        use_symbols=False,
    )

    assert password.isalpha()
    assert password.isupper()


def test_generate_password_lowercase_only():
    password = PasswordGenerator.generate(
        length=20,
        use_uppercase=False,
        use_lowercase=True,
        use_digits=False,
        use_symbols=False,
    )

    assert password.isalpha()
    assert password.islower()


def test_generate_password_digits_only():
    password = PasswordGenerator.generate(
        length=20,
        use_uppercase=False,
        use_lowercase=False,
        use_digits=True,
        use_symbols=False,
    )

    assert password.isdigit()


def test_generate_password_no_character_type_enabled():
    with pytest.raises(ValueError):
        PasswordGenerator.generate(
            length=16,
            use_uppercase=False,
            use_lowercase=False,
            use_digits=False,
            use_symbols=False,
        )


def test_generate_password_invalid_length():
    with pytest.raises(ValueError):
        PasswordGenerator.generate(
            length=0,
        )
