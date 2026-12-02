"""Prototype : alertes de sécurité sur le journal d'authentification du portail WMS.

À construire avec Claude Code. Le contrat ci-dessous est fixé par le test d'acceptation.

Règles métier
- FORCE_BRUTE : une même IP cumule au moins 5 échecs dans une fenêtre glissante de 10 minutes.
  Une seule alerte par IP. « debut » = premier échec de la fenêtre qui déclenche l'alerte.
  « utilisateur » = compte visé par l'échec qui déclenche l'alerte.
- SUCCES_APRES_ECHECS : un succès d'un utilisateur précédé d'au moins 3 échecs du MÊME utilisateur
  dans les 10 minutes qui précèdent, quelle que soit l'IP. « debut » = heure du succès.
- Tri chronologique sur « debut » (format ISO 8601).
"""


def alertes(chemin: str) -> list[dict]:
    """Renvoie [{"type", "debut", "ip", "utilisateur"}, ...]."""
    raise NotImplementedError("À construire avec Claude Code")
