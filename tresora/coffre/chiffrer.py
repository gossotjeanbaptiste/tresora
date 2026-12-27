import json

from cryptography.fernet import Fernet

from tresora import coffre


def chiffrer(octets):
    """Texte JSON {"sel", "chiffre"} à écrire sur le disque. ValueError si Trésora est verrouillé : jamais d'écriture en clair."""
    return json.dumps({"sel": coffre.COFFRE["sel"], "chiffre": Fernet(coffre.COFFRE["cle"]).encrypt(octets).decode()})
