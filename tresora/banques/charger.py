import json

from cryptography.fernet import Fernet
from cryptography.fernet import InvalidToken

from tresora import banques


def charger(dossier):
    etat = banques._lire_etat(dossier)
    if "chiffre" in etat:
        try:
            etat = json.loads(Fernet(banques.COFFRE["cle"]).decrypt(etat["chiffre"].encode()))
        except (InvalidToken, ValueError):  # surtout pas un état vide : il remplacerait le vrai à la prochaine écriture
            raise banques.ErreurBanque("Les données bancaires sont verrouillées : reconnecte-toi à Trésora.") from None
    for k, v in (("app_id", ""), ("liste", {}), ("en_attente", {}), ("comptes", {}), ("a_valider", []), ("vus", []), ("attente_debit", []), ("attente_validee", [])):
        etat.setdefault(k, v)
    return etat
