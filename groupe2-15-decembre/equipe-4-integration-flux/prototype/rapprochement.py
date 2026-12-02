"""Prototype : rapprocher les commandes du WMS et les expéditions du TMS.

À construire avec Claude Code. Le contrat ci-dessous est fixé par le test d'acceptation.

Règles métier
- Les identifiants de commande se comparent après suppression des espaces et passage en majuscules.
- Une commande peut partir en plusieurs expéditions : on additionne leurs colis.
- sans_expedition : commandes du WMS sans aucune expédition dans le TMS.
- ecarts_colis : commandes dont le total de colis expédiés diffère du WMS.
- expeditions_inconnues : expéditions du TMS dont la commande n'existe pas dans le WMS.
- Toutes les listes sont triées.
"""


def rapprocher(chemin_wms: str, chemin_tms: str) -> dict:
    """Renvoie {"sans_expedition": [...], "ecarts_colis": [{"order_id", "wms", "tms"}], "expeditions_inconnues": [...]}."""
    raise NotImplementedError("À construire avec Claude Code")
