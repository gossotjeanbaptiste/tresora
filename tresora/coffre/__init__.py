"""Chiffrement de ce que Trésora garde à côté du plan : données bancaires et sauvegarde."""

COFFRE = {"cle": b"", "sel": ""}  # clé tirée du mot de passe de connexion : en mémoire seulement, oubliée au verrouillage

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par coffre.nom
from .ouvrir import ouvrir  # noqa: E402,F401
from .chiffrer import chiffrer  # noqa: E402,F401
from .dechiffrer import dechiffrer  # noqa: E402,F401
