from flask import flash
from flask import redirect
from flask import url_for

from tresora import classeur
import tresora.app as appli


@appli.app.post("/fichier/restaurer")
def restaurer():
    chemin = appli.fichier_actuel()
    if not chemin or not chemin.is_file():
        raise classeur.ErreurClasseur("Choisis d'abord ton plan Excel sur la page Fichier.")
    classeur.restaurer(chemin, appli.SAUVEGARDES)
    flash("Version précédente restaurée. Celle que tu viens de quitter est devenue la sauvegarde : restaure à nouveau pour y revenir.", "ok")
    return redirect(url_for("fichier"))
