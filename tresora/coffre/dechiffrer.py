from cryptography.fernet import Fernet
from cryptography.fernet import InvalidToken

from tresora import coffre


def dechiffrer(contenu):
    """Octets d'origine de {"sel", "chiffre"}. ValueError si Trésora est verrouillé, ou si le mot de passe était un autre."""
    try:
        return Fernet(coffre.COFFRE["cle"]).decrypt(contenu["chiffre"].encode())
    except InvalidToken:
        raise ValueError("chiffré avec un autre mot de passe") from None
