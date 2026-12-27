import re

from tresora import banques


def _sans_reference(libelle):
    """Mots du libellé sans les références de la banque (tout mot avec 2 chiffres de suite) : « vir de m dupont »."""
    return " ".join(m for m in re.split(r"[^\w]+", banques._normal_espaces(libelle)) if m and not re.search(r"\d{2}", m))
