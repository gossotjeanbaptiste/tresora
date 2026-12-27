from pathlib import Path
import json
import os
import tempfile

from tresora import banques
from tresora import coffre


def enregistrer(dossier, etat):
    """Écrit l'état, chiffré."""
    try:
        contenu = coffre.chiffrer(json.dumps(etat, ensure_ascii=False).encode())
    except ValueError:
        raise banques.ErreurBanque("Les données bancaires sont verrouillées : reconnecte-toi à Trésora.") from None
    dossier = Path(dossier)
    dossier.mkdir(exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=dossier, suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(contenu)
    os.replace(tmp, dossier / "etat.json")  # jamais d'état à moitié écrit
