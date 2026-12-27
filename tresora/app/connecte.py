from flask import session

from tresora import banques


def connecte():
    """Session ouverte, et clé de etat.json encore en mémoire (oubliée si Trésora a été verrouillé depuis un autre navigateur)."""
    return session.get("connecte") is True and bool(banques.COFFRE["cle"])
