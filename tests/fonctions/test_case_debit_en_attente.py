from datetime import date
from datetime import timedelta

from tresora import banques
from tresora import classeur
from tresora.classeur import Classeur
import tresora.app as appli
from aides import etat_avec_compte, plan_essai, texte


def test_case_debit_en_attente(tmp_path, client, monkeypatch):
    jour = date.today()
    plan = plan_essai(tmp_path / "plan.xlsx", annee=jour.year)
    appli.choisir_fichier(plan)
    etat_avec_compte()
    lire = lambda: next(o for o in classeur.operations(Classeur(plan)) if o["libelle"] == "Hôtel")  # noqa: E731
    ecart = lambda: classeur.resume(Classeur(plan))["ecart"]  # noqa: E731
    synchro = lambda: texte(client.post("/banques/synchroniser", data={"csrf": client.jeton}, follow_redirects=True))  # noqa: E731
    depart = ecart()
    saisie = {"csrf": client.jeton, "date": jour.isoformat(), "libelle": "Hôtel", "montant": "80", "compte": "Compte courant",
              "sens": "depense", "remarque": "Metz", "attente": "on"}
    assert "Une rentrée ne peut pas être un débit en attente" in texte(
        client.post("/operations", data=saisie | {"sens": "rentree"}, follow_redirects=True))
    client.post("/operations", data=saisie)
    assert lire()["remarque"] == "En attente de débit, Metz" and ecart() == depart

    # la page Modifier montre la case cochée et la remarque seule ; décocher puis recocher ne crée pas d'écart
    page, url = texte(client.get(f"/operations/{lire()['ligne']}")), f"/operations/{lire()['ligne']}"
    assert 'name="attente" class="h-4 w-4 rounded border-zinc-400 dark:border-zinc-600" checked' in page and 'value="Metz"' in page
    modifie = saisie | {"empreinte": appli.empreinte(lire())}
    client.post(url, data={k: v for k, v in modifie.items() if k != "attente"})
    assert lire()["remarque"] == "Metz" and ecart() == depart
    client.post(url, data=modifie)
    assert lire()["remarque"] == "En attente de débit, Metz" and ecart() == depart

    # pas encore débitée : la case reste. Débitée 8 jours après (synchro simulée) : plus de case, pas de doublon, pas d'écart
    monkeypatch.setattr(banques, "solde", lambda *a: 500.0)
    monkeypatch.setattr(banques, "transactions", lambda *a: [])
    synchro()
    assert "En attente" in lire()["remarque"] and ecart() == depart
    monkeypatch.setattr(banques, "solde", lambda *a: 420.0)
    monkeypatch.setattr(banques, "depuis_banque", lambda t, uid, compte: banques._candidat(
        "b", min(jour + timedelta(days=8), date(jour.year, 12, 31)), "CARTE HOTEL", -80.0, compte, "banque"))
    monkeypatch.setattr(banques, "transactions", lambda *a: [{"entry_reference": "b"}])

    def ouvert(*a):
        raise classeur.ErreurClasseur("Le fichier est ouvert dans Excel")
    with monkeypatch.context() as m:
        m.setattr(classeur, "enregistrer", ouvert)
        assert "ouvert dans Excel" in synchro()
    assert "En attente" in lire()["remarque"]  # rien n'a été écrit : la synchro suivante s'en charge
    synchro()
    assert lire()["remarque"] == "Metz" and ecart() == depart and not banques.charger(appli.BANQUES)["a_valider"]
