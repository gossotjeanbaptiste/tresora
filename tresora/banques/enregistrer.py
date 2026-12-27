from pathlib import Path
import json
import os
import tempfile

from cryptography.fernet import Fernet

from tresora import banques


def enregistrer(dossier, etat):
    """Écrit l'état chiffré ; sans clé (Trésora verrouillé), refuse plutôt que d'écrire en clair."""
    if not banques.COFFRE["cle"]:
        raise banques.ErreurBanque("Les données bancaires sont verrouillées : reconnecte-toi à Trésora.")
    chiffre = Fernet(banques.COFFRE["cle"]).encrypt(json.dumps(etat, ensure_ascii=False).encode()).decode()
    dossier = Path(dossier)
    dossier.mkdir(exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=dossier, suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump({"sel": banques.COFFRE["sel"], "chiffre": chiffre}, f)
    os.replace(tmp, dossier / "etat.json")  # jamais d'état à moitié écrit
