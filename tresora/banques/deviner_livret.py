from datetime import date
import re

from tresora import banques
from tresora import classeur


def deviner_livret(libelle, compte, ops_plan):
    """« VIR LIVRET JEUNE … » sur le compte courant : virement avec ce livret (son solde suit sans être relié).
    Sans livret nommé (« VIR DE M DUPONT … ») : celui du dernier virement du plan au même libellé."""
    texte = " ".join(re.split(r"[^\w]+", banques._normal_espaces(libelle)))
    livrets = (("Livret jeune", r"\blivret jeune\b|\bliv jeune\b"), ("Livret A", r"\blivret a\b|\bliv a\b"))
    for nom, motif in livrets:
        if nom != compte and re.search(motif, texte):
            return "virement:" + nom
    if not banques._mot_cle(libelle):
        return ""  # « VIR 123 » : trop vague pour reconnaître un ancien virement
    for o in sorted(ops_plan, key=lambda o: (o["date"] or date.min, o["ligne"]), reverse=True):
        if o["categorie"] == classeur.VIREMENT and o["compte"] == compte \
                and banques._sans_reference(str(o["remarque"])) == banques._sans_reference(libelle):
            for nom, _ in livrets:
                if nom != compte and o["libelle"].endswith(nom):
                    return "virement:" + nom
    return ""
