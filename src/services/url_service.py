from urllib.parse import urlparse


class URLService:
    """
    Responsible for validating and normalizing URLs.
    """

    @staticmethod
    def is_url(value: str | None) -> bool:
        """
        Check whether the given value is a valid HTTP/HTTPS URL.
        """

        if not value:
            return False

        value = value.strip()

        if not value:
            return False

        if not value.startswith(("http://", "https://")):
            return False

        parsed = urlparse(value)

        return bool(parsed.netloc)