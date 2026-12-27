from base64 import urlsafe_b64encode
from datetime import datetime
from pathlib import Path
import secrets

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from tresora import banques


def ouvrir_etat(dossier, mot_de_passe):
    """À la connexion : tire du mot de passe la clé de etat.json, gardée en mémoire. Chiffre un état encore en clair.
    Faux si l'état vient d'un autre mot de passe : il est mis de côté, pas effacé."""
    brut = banques._lire_etat(dossier)
    sel = brut.get("sel") or secrets.token_hex(16)
    cle = Scrypt(salt=bytes.fromhex(sel), length=32, n=2**15, r=8, p=1).derive(mot_de_passe.encode())
    banques.COFFRE.update(cle=urlsafe_b64encode(cle), sel=sel)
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
