import json

import pytest

from aides import connecter, horloge
from tresora import banques
import tresora.app as appli


@pytest.mark.sans_connexion_auto
def test_etat_banque_chiffre_a_la_connexion(plan, client, monkeypatch):
    f = appli.BANQUES / "etat.json"
    appli.BANQUES.mkdir()
    f.write_text(json.dumps({"app_id": "app", "vus": ["LIBELLE SECRET"]}), encoding="utf-8")  # état en clair d'une version d'avant
    h = horloge(monkeypatch)
    connecter(client, h)
    assert "LIBELLE SECRET" not in f.read_text(encoding="utf-8") and "app_id" not in f.read_text(encoding="utf-8")
    assert banques.charger(appli.BANQUES)["vus"] == ["LIBELLE SECRET"]  # rien de perdu
    assert client.get("/banques").status_code == 200
    client.post("/deconnexion", data={"csrf": client.jeton})
    avant = f.read_bytes()
    with pytest.raises(banques.ErreurBanque):  # verrouillé : ni lu, ni remplacé par un état vide ou en clair
        banques.charger(appli.BANQUES)
    with pytest.raises(banques.ErreurBanque):
        banques.enregistrer(appli.BANQUES, {"app_id": "autre"})
    assert f.read_bytes() == avant
    client.get("/connexion")
    with client.session_transaction() as s:
        client.jeton = s["csrf"]
    connecter(client, h)
    assert banques.charger(appli.BANQUES)["vus"] == ["LIBELLE SECRET"]
