import pytest

from aides import connecter, horloge
import tresora.app as appli


@pytest.mark.sans_connexion_auto
def test_verrouiller_ferme_les_autres_navigateurs(plan, client, monkeypatch):
    h = horloge(monkeypatch)
    connecter(client, h)
    autre = appli.app.test_client()
    autre.get("/connexion")
    with autre.session_transaction() as s:
        autre.jeton = s["csrf"]
    connecter(autre, h)
    assert client.get("/banques").status_code == autre.get("/banques").status_code == 200
    autre.post("/deconnexion", data={"csrf": autre.jeton})
    assert client.get("/banques").headers["Location"].endswith("/connexion")  # la clé est oubliée : pas de page d'erreur
