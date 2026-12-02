"""Prototype : repérer les lots d'import en échec dans le journal et afficher le motif.

À construire avec Claude Code. Le contrat ci-dessous est fixé par le test d'acceptation.

Règles métier
- Un lot est en échec si sa ligne « fin statut=ECHEC » existe, ou s'il n'a aucune ligne « fin » (lot interrompu).
- Un lot terminé « fin statut=OK » n'est jamais en échec, même s'il a eu une erreur en cours de route.
- Le motif est celui de la PREMIÈRE ligne ERROR du lot. Les lignes WARN ne comptent pas.
- Sans ligne ERROR : motif « motif inconnu ». Sans ligne fin : motif « lot interrompu ».
- Les lignes qui ne respectent pas le format sont ignorées.
- Ordre de sortie : ordre de première apparition du lot dans le journal.
"""


def lots_en_echec(chemin_log: str) -> list[dict]:
    """Renvoie [{"lot", "transporteur", "motif"}, ...]."""
    raise NotImplementedError("À construire avec Claude Code")
