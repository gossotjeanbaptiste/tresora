import json
import os
import tempfile

from tresora import classeur
from tresora import coffre


def restaurer(chemin, dossier):
    """Échange le plan et sa sauvegarde : restaurer une 2e fois revient au plan de départ."""
    try:
        ancien = coffre.dechiffrer(json.loads(classeur.sauvegarde(dossier, chemin).read_text(encoding="utf-8")))
    except FileNotFoundError:
        raise classeur.ErreurClasseur("Il n'y a pas encore de sauvegarde de ce plan.") from None
    except (OSError, ValueError, KeyError):
        raise classeur.ErreurClasseur("La sauvegarde est illisible, ou protégée par un autre mot de passe.") from None
    fd, tmp = tempfile.mkstemp(suffix=".xlsx", dir=chemin.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(ancien)
        classeur.remplacer(tmp, chemin, dossier)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
