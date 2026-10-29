"""Applique data/board_roles.json aux form_options générés (postes du conseil)."""
import json
from pathlib import Path

_DATA = Path(__file__).resolve().parent.parent / "data" / "board_roles.json"


def apply(fo, path):
    """Ajoute fo["board_roles"] si la feuille a des contraintes connues ; sinon retire la clé héritée."""
    table = json.loads(_DATA.read_text()) if _DATA.exists() else {}
    fo.pop("board_roles", None)
    if path in table:
        fo["board_roles"] = table[path]
    return fo
