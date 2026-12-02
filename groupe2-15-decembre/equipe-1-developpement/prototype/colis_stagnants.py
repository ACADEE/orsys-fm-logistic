"""Prototype : colis dont le statut stagne au-delà d'un seuil.

À construire avec Claude Code. Le contrat ci-dessous est fixé par le test d'acceptation.

Règles métier
- Le dernier statut d'un colis est celui de l'événement le plus RÉCENT (event_time), pas la dernière ligne du fichier.
- Un colis DELIVERED ou RETURNED est terminé : il ne stagne jamais.
- « Au-delà du seuil » veut dire strictement plus de `seuil_heures` heures sans nouvel événement.
- heures_sans_mouvement est un entier, arrondi à l'heure inférieure.
- Tri : du colis le plus ancien au plus récent, puis par shipment_id.
"""
from datetime import datetime


def colis_stagnants(chemin_csv: str, maintenant: datetime, seuil_heures: int) -> list[dict]:
    """Renvoie [{"shipment_id", "site", "dernier_statut", "heures_sans_mouvement"}, ...]."""
    raise NotImplementedError("À construire avec Claude Code")


def ecrire_csv(lignes: list[dict], chemin: str) -> None:
    """Écrit le résultat en CSV séparé par des points-virgules, avec une ligne d'en-tête."""
    raise NotImplementedError("À construire avec Claude Code")
