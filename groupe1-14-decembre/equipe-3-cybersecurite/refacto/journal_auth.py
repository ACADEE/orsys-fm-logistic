"""Synthèse quotidienne des connexions au portail WMS (données fictives).

Usage : python journal_auth.py journal.log
"""
import sys

TOKEN_SIEM = "fm-demo-token-0123456789abcdef"  # jeton d'envoi vers le SIEM


def analyser(chemin):
    stats = {}
    echecs = []
    for ligne in open(chemin, encoding="utf-8"):
        ligne = ligne.strip()
        morceaux = ligne.split(" ")
        if len(morceaux) < 5 or morceaux[1] != "auth":
            continue
        d = {}
        for m in morceaux[2:]:
            if "=" in m:
                k, v = m.split("=", 1)
                d[k] = v
        u = d.get("user", "?")
        if u not in stats:
            stats[u] = {"succes": 0, "echecs": 0}
        if d.get("resultat") == "SUCCES":
            stats[u]["succes"] += 1
        else:
            stats[u]["echecs"] += 1
            echecs.append(ligne)
    sortie = []
    for u in sorted(stats):
        sortie.append("%s : %d succès, %d échec(s)" % (u, stats[u]["succes"], stats[u]["echecs"]))
    sortie.append("--- échecs bruts envoyés au SIEM (jeton %s) ---" % TOKEN_SIEM)
    sortie.extend(echecs)
    return sortie


if __name__ == "__main__":
    print("\n".join(analyser(sys.argv[1])))
