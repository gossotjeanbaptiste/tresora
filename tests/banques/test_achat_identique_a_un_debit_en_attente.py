from datetime import date

from tresora import banques
from aides import ops_du_plan


def test_achat_identique_a_un_debit_en_attente():
    plan = ops_du_plan((date(2027, 3, 1), "Café", "", -2.1), (date(2027, 3, 4), "Café", "", -2.1))
    plan[1]["remarque"] = "En attente de débit"
    cafe = lambda cle, jour: banques._candidat(cle, date(2027, 3, jour), "CARTE CAFE", -2.1, "Compte courant", "banque")  # noqa: E731
    etat = banques.charger("/dossier/absent")
    # le 1er café est débité le 3, plus près de celui en attente (le 4) : il ne prend pas sa place
    assert banques.trier([cafe("a", 3)], etat, plan, 2027) == (0, 1, 0)
    assert [bool(o.get("debitee")) for o in plan] == [True, False]
    plan[0].pop("debitee")
    assert banques.trier([cafe("a", 3), cafe("b", 14)], etat, plan, 2027) == (0, 1, 0)  # débité 10 jours après
    assert plan[1]["debitee"]
