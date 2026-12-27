from datetime import date

from tresora import banques


def test_virement_recu_d_un_livret_non_nomme():
    # la banque n'écrit que le nom du titulaire : on reprend le livret du dernier virement au même libellé
    virement = {"categorie": "Virement entre mes comptes", "compte": "Compte courant", "montant": 20.0}
    plan = [virement | {"ligne": 2, "date": date(2027, 1, 5), "libelle": "Virement depuis Livret A", "remarque": "VIR DE M JEAN DUPONT C24W111"},
            virement | {"ligne": 3, "date": date(2027, 1, 8), "libelle": "Virement depuis Livret jeune", "remarque": "VIR DE M JEAN DUPONT C24W222"},
            {"ligne": 4, "date": date(2027, 1, 9), "compte": "Compte courant", "montant": 75.0, "remarque": "",
             "libelle": "VIR INST JEAN MARTIN", "categorie": "Famille et proches (reçu)"}]
    etat = banques.charger("/dossier/absent")
    recus = ["VIR DE M JEAN DUPONT C24W333", "VIR INST JEAN DURAND"]
    banques.trier([banques._candidat(l, date(2027, 2, 1), l, 25.0, "Compte courant", "banque") for l in recus], etat, plan, 2027)
    assert [a["categorie"] for a in etat["a_valider"]] == ["virement:Livret jeune", "Famille et proches (reçu)"]
    # un libellé sans mot utile, ou sur un autre compte, ne suffit pas
    vague = [virement | {"ligne": 2, "date": date(2027, 1, 5), "libelle": "Virement depuis Livret A", "remarque": "VIR 111"}]
    assert banques.deviner_livret("VIR 222", "Compte courant", vague) == ""
    assert banques.deviner_livret("VIR DE M JEAN DUPONT C24W333", "Livret A", plan) == ""
