from tresora import classeur


def debiter(cl, ops):
    """Enlève « En attente de débit » aux opérations du plan retrouvées à la banque (« debitee », posé par trier) ; vrai s'il y en a."""
    passees = [o for o in ops if o.get("debitee") and classeur._en_attente(o)]
    for o in passees:
        classeur._ecrire_cellule(cl, o["ligne"], "Remarque", classeur._sans_attente(o["remarque"]) or None)
    classeur._suivre_soldes(cl)
    return bool(passees)
