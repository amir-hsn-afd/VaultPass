import secrets
import string


class PasswordGenerator:
    """
    Responsible for generating secure random passwords.
    """

    @staticmethod
    def generate(
        length: int = 16,
        use_uppercase: bool = True,
        use_lowercase: bool = True,
        use_digits: bool = True,
        use_symbols: bool = True,
    ) -> str:
        """
        Generate a cryptographically secure random password.
        """

        character_pool = ""

        if use_uppercase:
            character_pool += string.ascii_uppercase

        if use_lowercase:
            character_pool += string.ascii_lowercase

        if use_digits:
            character_pool += string.digits

        if use_symbols:
            character_pool += string.punctuation

        if not character_pool:
            raise ValueError(
                "At least one character type must be enabled."
            )

        if length <= 0:
            raise ValueError(
                "Password length must be greater than zero."
            )

        return "".join(
            secrets.choice(character_pool)
            for _ in range(length)
        )