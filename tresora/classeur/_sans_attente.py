import re


def _sans_attente(remarque):
    """La remarque sans la mention « En attente de débit »."""
    return re.sub(r"\(?(en )?attente de débit\)?[\s,;:.]*", "", str(remarque), flags=re.IGNORECASE).strip(" ,;")
