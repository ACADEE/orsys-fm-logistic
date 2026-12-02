"""Connecteur MCP de démonstration, en LECTURE SEULE, sur des données fictives.

Il expose le suivi des colis (evenements_colis.csv) à Claude Code via le protocole MCP (stdio).
Aucune dépendance : Python 3.12 standard. Déclaré dans le fichier .mcp.json à la racine du dépôt.
Test manuel : python mcp/serveur_suivi_fm.py, puis collez une requête JSON-RPC sur une ligne.
"""
import csv
import json
import sys
from datetime import datetime
from pathlib import Path

DONNEES = Path(__file__).parent / "evenements_colis.csv"
MAINTENANT = datetime(2026, 12, 14, 9, 0)  # horloge figée : les données sont fictives

OUTILS = [
    {
        "name": "historique_colis",
        "description": "Historique chronologique des événements d'un colis (données fictives FM Logistic).",
        "inputSchema": {
            "type": "object",
            "properties": {"shipment_id": {"type": "string", "description": "Ex. EXP-7038"}},
            "required": ["shipment_id"],
        },
    },
    {
        "name": "colis_sans_mouvement",
        "description": "Colis non livrés sans nouvel événement depuis plus de N heures, au 14/12/2026 9 h.",
        "inputSchema": {
            "type": "object",
            "properties": {"seuil_heures": {"type": "integer", "minimum": 1}},
            "required": ["seuil_heures"],
        },
    },
]


def _evenements():
    with open(DONNEES, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=";"))


def historique_colis(shipment_id):
    evts = [e for e in _evenements() if e["shipment_id"] == shipment_id.strip().upper()]
    return sorted(evts, key=lambda e: e["event_time"]) or f"Aucun colis {shipment_id} dans les données fictives."


def colis_sans_mouvement(seuil_heures):
    dernier = {}
    for e in _evenements():
        if e["shipment_id"] not in dernier or e["event_time"] > dernier[e["shipment_id"]]["event_time"]:
            dernier[e["shipment_id"]] = e
    resultat = []
    for e in dernier.values():
        heures = int((MAINTENANT - datetime.fromisoformat(e["event_time"])).total_seconds() // 3600)
        if e["status"] not in ("DELIVERED", "RETURNED") and heures > int(seuil_heures):
            resultat.append({**e, "heures_sans_mouvement": heures})
    return sorted(resultat, key=lambda e: -e["heures_sans_mouvement"])


def repondre(requete):
    methode, rid = requete.get("method"), requete.get("id")
    if rid is None:  # notification : pas de réponse
        return None
    if methode == "initialize":
        version = requete.get("params", {}).get("protocolVersion", "2025-06-18")
        res = {"protocolVersion": version, "capabilities": {"tools": {}},
               "serverInfo": {"name": "suivi-fm-fictif", "version": "1.0.0"}}
    elif methode == "tools/list":
        res = {"tools": OUTILS}
    elif methode == "tools/call":
        p = requete.get("params", {})
        nom, args = p.get("name"), p.get("arguments", {})
        try:
            if nom == "historique_colis":
                donnees = historique_colis(args["shipment_id"])
            elif nom == "colis_sans_mouvement":
                donnees = colis_sans_mouvement(args["seuil_heures"])
            else:
                raise ValueError(f"outil inconnu : {nom}")
            res = {"content": [{"type": "text", "text": json.dumps(donnees, ensure_ascii=False, indent=2)}]}
        except Exception as exc:  # l'erreur est renvoyée à Claude, pas avalée
            res = {"content": [{"type": "text", "text": f"Erreur : {exc}"}], "isError": True}
    elif methode == "ping":
        res = {}
    else:
        return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Méthode non gérée : {methode}"}}
    return {"jsonrpc": "2.0", "id": rid, "result": res}


def main():
    for ligne in sys.stdin:
        if not ligne.strip():
            continue
        reponse = repondre(json.loads(ligne))
        if reponse is not None:
            sys.stdout.write(json.dumps(reponse, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
