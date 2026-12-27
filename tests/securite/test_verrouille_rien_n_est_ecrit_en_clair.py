import pytest

from tresora import classeur
from tresora import coffre
from tresora.classeur import Classeur
from aides import op, plan_essai


def test_verrouille_rien_n_est_ecrit_en_clair(tmp_path):
    p, dossier = plan_essai(tmp_path / "p.xlsx"), tmp_path / "s"
    avant, c = p.read_bytes(), Classeur(p)
    classeur.ajouter(c, op())
    coffre.COFFRE["cle"] = b""
    with pytest.raises(classeur.ErreurClasseur, match="verrouillé"):
        classeur.enregistrer(c, dossier)
    assert p.read_bytes() == avant and not dossier.exists()  # pas de sauvegarde possible : pas d'écriture
