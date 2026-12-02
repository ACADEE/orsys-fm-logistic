"""Indicateurs hebdomadaires de ponctualité par site (données fictives).

Utilisé pour le comité de pilotage du lundi.
Usage : python rapport_kpi.py livraisons.csv
"""
import csv, sys
from datetime import date

def rapport(chemin):
    d = {}
    for r in csv.DictReader(open(chemin, encoding="utf-8"), delimiter=";"):
        s = r["site"]
        if not s in d:
            d[s] = [0, 0, 0, 0]  # total, a l'heure, en retard, non livre
        d[s][0] += 1
        if r["livre_le"] == "":
            d[s][3] += 1
        else:
            p = date.fromisoformat(r["promis_le"])
            l = date.fromisoformat(r["livre_le"])
            if l <= p:
                d[s][1] += 1
            else:
                d[s][2] += 1
    lignes = ["| Site | Livraisons | À l'heure | En retard | Non livrées | Ponctualité |", "|---|---|---|---|---|---|"]
    tt = [0, 0, 0, 0]
    for s in sorted(d):
        v = d[s]
        for i in range(4):
            tt[i] += v[i]
        livrees = v[1] + v[2]
        if livrees == 0:
            pct = "n/a"
        else:
            pct = str(round(100 * v[1] / livrees, 1)) + " %"
        lignes.append("| %s | %d | %d | %d | %d | %s |" % (s, v[0], v[1], v[2], v[3], pct))
    lignes.append("| **Total** | %d | %d | %d | %d | %s |" % (tt[0], tt[1], tt[2], tt[3], str(round(100 * tt[1] / (tt[1] + tt[2]), 1)) + " %"))
    return "\n".join(lignes)

if __name__ == "__main__":
    print(rapport(sys.argv[1]))
