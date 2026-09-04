import pytest

from src.services.settings_manager import SettingsManager


def test_default_settings(tmp_path):
    settings_path = tmp_path / "settings.json"

    settings = SettingsManager(settings_path)

    assert settings.get("clipboard_clear_seconds") == 30
    assert settings.get("password_length") == 16
    assert settings.get("use_uppercase") is True
    assert settings.get("use_lowercase") is True
    assert settings.get("use_digits") is True
    assert settings.get("use_symbols") is True


def test_set_setting(tmp_path):
    settings_path = tmp_path / "settings.json"

    settings = SettingsManager(settings_path)

    settings.set("password_length", 24)

    assert settings.get("password_length") == 24


def test_settings_persistence(tmp_path):
    settings_path = tmp_path / "settings.json"

    settings = SettingsManager(settings_path)
    settings.set("password_length", 24)

    new_settings = SettingsManager(settings_path)

    assert new_settings.get("password_length") == 24


def test_unknown_setting(tmp_path):
    settings_path = tmp_path / "settings.json"

    settings = SettingsManager(settings_path)

    with pytest.raises(ValueError):
        settings.set("unknown_setting", 123)


def test_invalid_clipboard_clear_seconds(tmp_path):
    settings_path = tmp_path / "settings.json"

    settings = SettingsManager(settings_path)

    with pytest.raises(ValueError):
        settings.set("clipboard_clear_seconds", -1)


def test_invalid_password_length(tmp_path):
    settings_path = tmp_path / "settings.json"

    settings = SettingsManager(settings_path)

    with pytest.raises(ValueError):
        settings.set("password_length", 0)


def test_invalid_boolean_setting(tmp_path):
    settings_path = tmp_path / "settings.json"

    settings = SettingsManager(settings_path)

    with pytest.raises(ValueError):
        settings.set("use_uppercase", "yes")