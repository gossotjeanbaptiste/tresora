from base64 import urlsafe_b64encode

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from tresora import coffre


def ouvrir(mot_de_passe, sel):
    """Tire la clé du mot de passe et la garde en mémoire."""
    cle = Scrypt(salt=bytes.fromhex(sel), length=32, n=2**15, r=8, p=1).derive(mot_de_passe.encode())
    coffre.COFFRE.update(cle=urlsafe_b64encode(cle), sel=sel)
