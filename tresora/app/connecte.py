from flask import session

from tresora import coffre


def connecte():
    """Session ouverte, et clé du coffre encore en mémoire (oubliée si Trésora a été verrouillé depuis un autre navigateur)."""
    return session.get("connecte") is True and bool(coffre.COFFRE["cle"])
