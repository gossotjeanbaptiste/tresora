from tresora import classeur


def _pareilles(c, d, ops_plan):
    """Opérations du plan qui peuvent être l'opération bancaire c du jour d : même compte, même montant, à 3 jours près ; la plus proche d'abord.
    Une opération « En attente de débit » peut passer jusqu'à 10 jours après, et ne sert que si aucune autre ne convient."""
    return sorted((o for o in ops_plan if o["compte"] == c["compte"] and round(o["montant"], 2) == c["montant"]
                   and -3 <= (d - o["date"]).days <= (10 if classeur._en_attente(o) else 3)),
                  key=lambda o: (classeur._en_attente(o), abs((o["date"] - d).days)))
