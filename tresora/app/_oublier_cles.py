from tresora import coffre
import tresora.app as appli


def _oublier_cles():
    """Verrouillage : la clé bancaire et celle du coffre quittent la mémoire."""
    appli.CLE["pem"] = ""
    coffre.COFFRE["cle"] = b""
