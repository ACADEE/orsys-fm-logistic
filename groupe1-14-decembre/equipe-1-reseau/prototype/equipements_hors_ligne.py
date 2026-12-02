"""Prototype : équipements réseau d'entrepôt hors ligne depuis trop longtemps.

À construire avec Claude Code. Le contrat ci-dessous est fixé par le test d'acceptation.

Règles métier
- L'état courant d'un équipement est celui de sa dernière mesure.
- Un équipement est hors ligne si son état courant est DOWN.
- La durée court depuis le DÉBUT de la panne en cours. Un équipement qui est revenu UP puis retombé
  repart de zéro au dernier passage à DOWN.
- On ne garde que les équipements hors ligne depuis strictement plus de `seuil_minutes` minutes.
- minutes_hors_ligne est un entier (minutes entières).
- Tri : la panne la plus longue en premier, puis par nom d'équipement.
"""
from datetime import datetime


def equipements_hors_ligne(chemin: str, maintenant: datetime, seuil_minutes: int) -> list[dict]:
    """Renvoie [{"site", "equipement", "ip", "minutes_hors_ligne"}, ...]."""
    raise NotImplementedError("À construire avec Claude Code")
