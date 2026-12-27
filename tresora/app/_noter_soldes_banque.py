from datetime import date

from tresora import classeur
from tresora.classeur import ErreurClasseur
import tresora.app as appli


def _noter_soldes_banque(c, ops, etat, relies):
    """Après une synchro, enlève « En attente de débit » aux opérations débitées, puis note dans Synthèse le solde donné par la banque
    pour les comptes reliés. Sans les opérations encore à valider : leur montant s'ajoutera quand elles entreront dans le plan.
    Renvoie un avertissement ou ""."""
    try:
        change, soldes = classeur.debiter(c, ops), {}
        if classeur.annee(c) == date.today().year:  # le solde d'aujourd'hui ne va pas dans le plan d'une autre année
            for compte in {cpt["plan"] for cpt in relies.values()}:
                banque = [cpt["solde"] for cpt in relies.values() if cpt["plan"] == compte]
                if None not in banque:
                    soldes[compte] = (sum(banque)
                                      - sum(a["montant"] for a in etat["a_valider"] if a["compte"] == compte and not a.get("venait_attente"))
                                      # validées avant que la banque les débite : déjà dans le plan, pas encore dans son solde
                                      + sum(a["montant"] for a in etat["attente_validee"] if a["compte"] == compte and a.get("venait_attente")))
        if classeur.noter_soldes(c, soldes) or change:
            classeur.enregistrer(c, appli.SAUVEGARDES)
        return ""
    except ErreurClasseur as e:
        return f" Soldes de Synthèse pas mis à jour : {e}"
