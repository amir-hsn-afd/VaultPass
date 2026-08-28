import json
from pathlib import Path


class SettingsManager:
    """
    Responsible for managing VaultPass application settings.
    """

    DEFAULT_SETTINGS = {
        "clipboard_clear_seconds": 30,
        "password_length": 16,
        "use_uppercase": True,
        "use_lowercase": True,
        "use_digits": True,
        "use_symbols": True,
    }

    def __init__(self, settings_path: Path):
        self.settings_path = settings_path
        self._settings = self._load()


    def _load(self) -> dict:
        """
        Load settings from disk.
        """

        if not self.settings_path.exists():
            return self.DEFAULT_SETTINGS.copy()

        with self.settings_path.open(
            "r",
            encoding="utf-8",
        ) as file:
            return json.load(file)


    def get(self, key: str):
        """
        Get a setting value.
        """

        return self._settings.get(key)


    def set(self, key: str, value) -> None:
        """
        Update a setting value.
        """

        self._validate(key, value)

        self._settings[key] = value
        self._save()


    def _validate(self, key: str, value) -> None:
        """
        Validate a setting key and value.
        """

        if key not in self.DEFAULT_SETTINGS:
            raise ValueError(
                f"Unknown setting: {key}"
            )

        if key == "clipboard_clear_seconds":
            if type(value) is not int or value < 0:
                raise ValueError(
                    "clipboard_clear_seconds must be a non-negative integer."
                )

        elif key == "password_length":
            if type(value) is not int or value <= 0:
                raise ValueError(
                    "password_length must be a positive integer."
                )

        elif key in {
            "use_uppercase",
            "use_lowercase",
            "use_digits",
            "use_symbols",
        }:
            if not isinstance(value, bool):
                raise ValueError(
                    f"{key} must be a boolean."
                )


    def _save(self) -> None:
        """
        Save current settings to disk.
        """

        self.settings_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with self.settings_path.open(
            "w",
            encoding="utf-8",
        ) as file:
            json.dump(
                self._settings,
                file,
                indent=4,
            )