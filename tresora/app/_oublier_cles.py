from tresora import banques
import tresora.app as appli


def _oublier_cles():
    """Verrouillage : la clé bancaire et celle de etat.json quittent la mémoire."""
    appli.CLE["pem"] = ""
    banques.COFFRE["cle"] = b""
