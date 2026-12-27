from pathlib import Path


def sauvegarde(dossier, chemin):
    """Fichier de l'unique sauvegarde (chiffrée) du plan chemin."""
    return Path(dossier) / f"{Path(chemin).stem}.sauvegarde"
