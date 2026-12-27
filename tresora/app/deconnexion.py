from flask import redirect
from flask import session
from flask import url_for

import tresora.app as appli


@appli.app.post("/deconnexion")
def deconnexion():
    session.clear()
    appli._oublier_cles()  # verrouiller Trésora verrouille aussi les données bancaires
    return redirect(url_for("connexion"))
