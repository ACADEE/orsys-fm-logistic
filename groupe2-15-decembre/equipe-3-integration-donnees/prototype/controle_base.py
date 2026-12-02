"""Prototype : doublons et événements sans expédition dans la base de suivi (SQLite fictive).

À construire avec Claude Code. Le contrat ci-dessous est fixé par le test d'acceptation.
Créez la base avec : python creer_base.py  (ou laissez le test la créer en mémoire).

Règles métier
- Un doublon est un couple (carrier_id, event_id) présent plus d'une fois dans `evenements`.
  Le même event_id chez deux transporteurs différents n'est PAS un doublon.
- Un orphelin est un événement dont le shipment_id n'existe pas dans `expeditions`.
  La comparaison est exacte : la casse compte.
- Écrivez les requêtes en SQL, pas en boucles Python.
"""
import sqlite3


def doublons(conn: sqlite3.Connection) -> list[tuple]:
    """Renvoie [(carrier_id, event_id, nb_occurrences), ...] trié par carrier_id puis event_id."""
    raise NotImplementedError("À construire avec Claude Code")


def orphelins(conn: sqlite3.Connection) -> list[tuple]:
    """Renvoie [(id, carrier_id, event_id, shipment_id), ...] trié par id."""
    raise NotImplementedError("À construire avec Claude Code")
