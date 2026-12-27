import os
import tempfile

from tresora import classeur


def enregistrer(cl, dossier_sauvegardes):
    """Sauvegarde l'ancienne version, puis remplace le fichier d'un coup."""
    classeur._suivre_soldes(cl)
    classeur._validations(cl)
    cl.wb.calculation.fullCalcOnLoad = True  # Excel recalcule tout à l'ouverture
    fd, tmp = tempfile.mkstemp(suffix=".xlsx", dir=cl.chemin.parent)
    os.close(fd)
    try:
        cl.wb.save(tmp)
        classeur.remplacer(tmp, cl.chemin, dossier_sauvegardes)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
