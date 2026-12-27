import threading

import tresora.app as appli


def _programmer_oubli():
    """(Re)lance le compte à rebours qui efface les clés de la mémoire."""
    if appli.MINUTERIE["oubli"]:
        appli.MINUTERIE["oubli"].cancel()
    appli.MINUTERIE["oubli"] = minuterie = threading.Timer(appli.INACTIVITE, appli._oublier_cles)
    minuterie.daemon = True  # n'empêche pas Trésora de s'arrêter
    minuterie.start()
