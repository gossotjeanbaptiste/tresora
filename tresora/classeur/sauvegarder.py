import os

from tresora import classeur
from tresora import coffre


def sauvegarder(chemin, dossier):
    """Garde le plan, chiffré, à la place de sa sauvegarde précédente."""
    f = classeur.sauvegarde(dossier, chemin)
    try:
        contenu = coffre.chiffrer(chemin.read_bytes())
    except ValueError:
        raise classeur.ErreurClasseur("Trésora s'est verrouillé : reconnecte-toi. Rien n'a été modifié.") from None
    tmp = f.with_suffix(".tmp")
    try:
        f.parent.mkdir(parents=True, exist_ok=True)
        tmp.write_text(contenu, encoding="utf-8")
        os.replace(tmp, f)  # jamais de sauvegarde à moitié écrite
    except OSError as e:
        raise classeur.ErreurClasseur(f"La sauvegarde n'a pas pu être écrite ({f}). Rien n'a été modifié.") from e
