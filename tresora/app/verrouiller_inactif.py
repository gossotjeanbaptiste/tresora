from flask import session

import tresora.app as appli


@appli.app.before_request
def verrouiller_inactif():
    """15 minutes sans rien faire : Trésora se verrouille (mot de passe redemandé, clés oubliées)."""
    if not session.get("connecte"):
        return
    maintenant = appli.maintenant()
    if maintenant - session.get("vu", 0) > appli.INACTIVITE:
        session.clear()
        session["verrouille"] = True  # dit pourquoi sur la page de connexion
        appli._oublier_cles()
        return  # exiger_connexion renvoie vers la connexion ; une écriture en cours n'a pas lieu
    session["vu"] = maintenant
    appli._programmer_oubli()
