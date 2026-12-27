import pytest

from aides import connecter, horloge, texte
from tresora import classeur
from tresora.classeur import Classeur


@pytest.mark.sans_connexion_auto
def test_restaurer_la_sauvegarde(plan, client, monkeypatch):
    h = horloge(monkeypatch)
    connecter(client, h)
    assert "Restaurer la sauvegarde" not in texte(client.get("/fichier"))  # rien à restaurer
    assert "pas encore de sauvegarde" in texte(client.post("/fichier/restaurer", data={"csrf": client.jeton}, follow_redirects=True))
    client.post("/operations", data={"csrf": client.jeton, "date": "2026-03-01", "libelle": "Erreur", "montant": "1",
                                     "compte": "Compte courant", "sens": "depense"})
    noms = lambda: [o["libelle"] for o in classeur.operations(Classeur(plan))]  # noqa: E731
    assert "Erreur" in noms()
    client.post("/deconnexion", data={"csrf": client.jeton})  # la sauvegarde se relit après une nouvelle connexion
    client.get("/connexion")
    with client.session_transaction() as s:
        client.jeton = s["csrf"]
    connecter(client, h)
    assert "Restaurer la sauvegarde" in texte(client.get("/fichier"))
    assert "Version précédente restaurée" in texte(client.post("/fichier/restaurer", data={"csrf": client.jeton}, follow_redirects=True))
    assert "Erreur" not in noms()
