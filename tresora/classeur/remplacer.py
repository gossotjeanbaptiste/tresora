import os

from tresora import classeur


def remplacer(tmp, chemin, dossier):
    """Sauvegarde le plan dans dossier, puis met le fichier tmp à sa place, d'un coup (jamais à moitié écrit)."""
    f = classeur.sauvegarde(dossier, chemin)
    avant = f.read_bytes() if f.exists() else None
    classeur.sauvegarder(chemin, dossier)
    try:
        os.replace(tmp, chemin)
    except PermissionError as e:
        if avant:
            f.write_bytes(avant)  # rien n'a changé : la seule sauvegarde ne doit pas devenir une copie du plan actuel
        raise classeur.ErreurClasseur("Le fichier est ouvert dans Excel : ferme-le, puis réessaie.") from e
    for vieille in classeur.sauvegardes(dossier, chemin.stem):
        vieille.unlink()
