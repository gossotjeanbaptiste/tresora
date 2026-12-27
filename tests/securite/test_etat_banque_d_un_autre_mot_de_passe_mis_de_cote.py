import pytest

from aides import connecter, horloge, texte
from tresora import banques
from tresora import coffre
import tresora.app as appli


@pytest.mark.sans_connexion_auto
def test_etat_banque_d_un_autre_mot_de_passe_mis_de_cote(plan, client, monkeypatch):
    coffre.ouvrir("ancien mot de passe", "0a" * 16)
    banques.enregistrer(appli.BANQUES, {"app_id": "app"})
    ancien = (appli.BANQUES / "etat.json").read_bytes()
    connecter(client, horloge(monkeypatch))  # un autre mot de passe (config.json supprimé, puis choisi à nouveau)
    assert "autre mot de passe" in texte(client.get("/fichier"))
    assert banques.charger(appli.BANQUES)["app_id"] == ""
    assert [f.read_bytes() for f in appli.BANQUES.glob("etat ancien mot de passe *.json")] == [ancien]
