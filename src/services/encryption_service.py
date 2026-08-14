import base64
from cryptography.fernet import Fernet, InvalidToken
from os import urandom
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from src.utils.constants import KDF_ITERATIONS



class EncryptionError(Exception):
    """
    Raised when an encryption or decryption operation fails.
    """
    pass



class EncryptionService:
    """
    Responsible for encrypting and decrypting sensitive data.
    """
    
    def __init__(self, key: bytes):

        self._key = key
        self._cipher = Fernet(key)


    @staticmethod
    def generate_salt() -> bytes:
        """
        Generate random salt
        """
        salt = urandom(16)
        return salt


    @staticmethod
    def derive_key(
        master_password : str,
        salt : bytes,
    ) -> bytes :
        """
        Generate a Fernet-compatible key from a master password.
        """
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=KDF_ITERATIONS
        )
        key = kdf.derive(
            master_password.encode('utf-8')
        )
        fernet_format = base64.urlsafe_b64encode(key)
        return fernet_format


    def encrypt(self, plaintext: str) -> str:
        """
        Encrypt plain text.
        """
        ciphertext = self._cipher.encrypt(plaintext.encode('utf-8'))
        return ciphertext.decode('utf-8')


    def decrypt(self, ciphertext: str) -> str:
        """
        Decrypt encrypted text.
        """
        try: 
            plaintext = self._cipher.decrypt(ciphertext.encode('utf-8'))
            return plaintext.decode('utf-8')
        except InvalidToken as error:
            raise EncryptionError("Failed to decrypt data.") from error

