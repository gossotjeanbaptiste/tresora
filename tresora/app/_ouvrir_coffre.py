import secrets

from tresora import banques
from tresora import coffre
import tresora.app as appli


def _ouvrir_coffre(mot_de_passe):
    """À la connexion. Le sel reste dans config.json ; s'il manque (réglages supprimés), on reprend celui de etat.json."""
    sel = appli.lire_config().get("sel")
    if not sel:
        sel = banques._lire_etat(appli.BANQUES).get("sel") or secrets.token_hex(16)
        appli.ecrire_config(sel=sel)
    coffre.ouvrir(mot_de_passe, sel)
