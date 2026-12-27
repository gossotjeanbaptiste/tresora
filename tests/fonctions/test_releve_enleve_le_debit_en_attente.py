from datetime import date
import io

from tresora import classeur
from tresora.classeur import Classeur
import tresora.app as appli
from aides import op, texte


def test_releve_enleve_le_debit_en_attente(plan, client):
    c = Classeur(plan)
    classeur.ajouter(c, op(date=date(2026, 3, 1), libelle="Hôtel", montant=-80.0, remarque="En attente de débit"))
    classeur.enregistrer(c, appli.SAUVEGARDES)
    ecart = classeur.resume(Classeur(plan))["ecart"]
    releve = "Date;Libellé;Montant\n06/03/2026;CARTE HOTEL;-80,00\n".encode()
    rep = client.post("/banques/releve", data={"csrf": client.jeton, "compte": "Compte courant", "releve": (io.BytesIO(releve), "r.csv")},
                      follow_redirects=True)
    assert "0 nouvelle à valider, 1 déjà dans le plan" in texte(rep)
    c = Classeur(plan)
    assert next(o for o in classeur.operations(c) if o["libelle"] == "Hôtel")["remarque"] == ""
    assert classeur.resume(c)["ecart"] == ecart
