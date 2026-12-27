from datetime import datetime
from pathlib import Path

from tresora import banques


def reprendre_etat(dossier):
    """À la connexion : chiffre un état encore en clair. Faux si l'état vient d'un autre mot de passe : il est mis de côté, pas effacé."""
    brut = banques._lire_etat(dossier)
    if "chiffre" in brut:
        try:
            banques.charger(dossier)
        except banques.ErreurBanque:
            f = Path(dossier) / "etat.json"
            f.replace(f.with_name(f"etat ancien mot de passe {datetime.now():%Y-%m-%d_%H-%M-%S}.json"))
            return False
    elif brut:
        banques.enregistrer(dossier, brut)
    return True
