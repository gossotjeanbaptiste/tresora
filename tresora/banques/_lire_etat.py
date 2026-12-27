from pathlib import Path
import json


def _lire_etat(dossier):
    """Contenu brut de etat.json : {"sel", "chiffre"}, ou l'état en clair des versions d'avant ; {} s'il manque ou est illisible."""
    try:
        return json.loads((Path(dossier) / "etat.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
