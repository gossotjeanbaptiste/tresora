from tresora import classeur
from tresora.classeur import Classeur
from aides import op, plan_essai


def test_une_seule_sauvegarde_chiffree(tmp_path):
    dossier, versions = tmp_path / "s", []
    p, voisin = plan_essai(tmp_path / "Budget.xlsx"), plan_essai(tmp_path / "Budget 2025.xlsx")
    classeur.enregistrer(Classeur(voisin), dossier)
    anciennes = [dossier / f"{nom} 2026-12-2{i}_10-00-00-000000.xlsx" for nom in ("Budget", "Budget 2025") for i in (1, 2)]
    for f in anciennes:
        f.write_bytes(b"en clair")  # laissées par une version d'avant
    for i in range(3):
        versions.append(p.read_bytes())
        c = Classeur(p)
        classeur.ajouter(c, op(libelle=f"n{i}"))
        classeur.enregistrer(c, dossier)
    # une par plan, et les anciennes copies en clair de ce plan (pas du voisin) sont parties
    assert sorted(f.name for f in dossier.iterdir()) == sorted(["Budget.sauvegarde", "Budget 2025.sauvegarde"] + [f.name for f in anciennes[2:]])
    assert b"PK" != (dossier / "Budget.sauvegarde").read_bytes()[:2] and versions[-1] not in (dossier / "Budget.sauvegarde").read_bytes()
    actuel = p.read_bytes()
    classeur.restaurer(p, dossier)
    assert p.read_bytes() == versions[-1]
    classeur.restaurer(p, dossier)
    assert p.read_bytes() == actuel  # restaurer deux fois ne perd rien
