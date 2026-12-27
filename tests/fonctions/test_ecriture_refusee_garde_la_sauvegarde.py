import os

import pytest

from tresora import classeur
from tresora.classeur import Classeur
from aides import op, plan_essai


def test_ecriture_refusee_garde_la_sauvegarde(tmp_path, monkeypatch):
    p, dossier = plan_essai(tmp_path / "p.xlsx"), tmp_path / "s"
    c = Classeur(p)
    classeur.ajouter(c, op())
    classeur.enregistrer(c, dossier)
    sauvegarde, plan, vrai = classeur.sauvegarde(dossier, p).read_bytes(), p.read_bytes(), os.replace

    def ouvert_dans_excel(a, b):
        if b == p:
            raise PermissionError
        vrai(a, b)

    monkeypatch.setattr("os.replace", ouvert_dans_excel)
    for ecrire in (lambda: classeur.enregistrer(Classeur(p), dossier), lambda: classeur.restaurer(p, dossier)):
        with pytest.raises(classeur.ErreurClasseur, match="ouvert dans Excel"):
            ecrire()
        assert classeur.sauvegarde(dossier, p).read_bytes() == sauvegarde and p.read_bytes() == plan
    assert not list(tmp_path.glob("tmp*"))
