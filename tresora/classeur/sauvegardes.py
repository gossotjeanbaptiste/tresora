from glob import escape
from pathlib import Path


def sauvegardes(dossier, nom):
    """Anciennes sauvegardes en clair du plan nom (sans .xlsx), faites avant la 1.4 ; jamais celles d'un plan au nom proche."""
    return sorted(Path(dossier).glob(f"{escape(nom)} [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]_*.xlsx"))
