from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import hmac
from os import urandom

from src.utils.constants import KDF_ITERATIONS


class AuthenticationService:
    """
    Responsible for authenticating the VaultPass user.
    """
    
    @staticmethod
    def generate_salt() -> bytes:
        """
        Generate random salt for password hashing.
        """
        salt = urandom(16)
        return salt


    @staticmethod
    def hash_password(
        password : str,
        salt : bytes,
    ) -> bytes:

        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=KDF_ITERATIONS,
        )

        return kdf.derive(password.encode('utf-8'))


    @staticmethod
    def verify_password(
        password : str,
        stored_hash : bytes,
        salt : bytes,
    ) -> bool:

        password_hash = AuthenticationService.hash_password(
            password,
            salt,
        )

        return hmac.compare_digest(
            password_hash,
            stored_hash,
        )