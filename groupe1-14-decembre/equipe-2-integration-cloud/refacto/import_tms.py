"""Import d'un lot d'expéditions exporté par le TMS (données fictives).

Ce script tourne en production depuis 2019. Personne n'ose plus le toucher.
Usage : python import_tms.py lot.csv sortie/
"""
import csv
import json
import os
import sys

STATUTS = ["CREATED", "PICKED_UP", "IN_TRANSIT", "DELIVERED", "RETURNED"]
erreurs = []
resultat = {}


def run(chemin, dossier_sortie):
    global erreurs, resultat
    erreurs = []
    resultat = {"lignes_lues": 0, "lignes_valides": 0, "par_transporteur": {}, "poids_total_kg": 0.0}
    if not os.path.exists(chemin):
        print("ERREUR fichier introuvable : " + chemin)
        return 2
    f = open(chemin, encoding="utf-8")
    r = csv.DictReader(f, delimiter=";")
    n = 1
    for l in r:
        n = n + 1
        resultat["lignes_lues"] += 1
        ok = True
        for c in ["shipment_id", "carrier_id", "status", "weight_kg", "site"]:
            if c not in l or l[c] is None or l[c].strip() == "":
                erreurs.append("ligne " + str(n) + " : champ " + c + " manquant")
                ok = False
                break
        if ok:
            if l["status"].strip().upper() not in STATUTS:
                erreurs.append("ligne " + str(n) + " : statut inconnu " + l["status"].strip())
                ok = False
        if ok:
            try:
                p = float(l["weight_kg"].replace(",", "."))
                if p <= 0:
                    erreurs.append("ligne " + str(n) + " : poids négatif ou nul")
                    ok = False
            except Exception:
                erreurs.append("ligne " + str(n) + " : poids illisible " + l["weight_kg"])
                ok = False
        if ok:
            resultat["lignes_valides"] += 1
            t = l["carrier_id"].strip().upper()
            if t not in resultat["par_transporteur"]:
                resultat["par_transporteur"][t] = {"expeditions": 0, "livrees": 0, "poids_kg": 0.0}
            resultat["par_transporteur"][t]["expeditions"] += 1
            if l["status"].strip().upper() == "DELIVERED":
                resultat["par_transporteur"][t]["livrees"] += 1
            resultat["par_transporteur"][t]["poids_kg"] = round(resultat["par_transporteur"][t]["poids_kg"] + p, 2)
            resultat["poids_total_kg"] = round(resultat["poids_total_kg"] + p, 2)
    f.close()
    if not os.path.exists(dossier_sortie):
        os.makedirs(dossier_sortie)
    o = open(os.path.join(dossier_sortie, "synthese.json"), "w", encoding="utf-8")
    json.dump(resultat, o, ensure_ascii=False, indent=2, sort_keys=True)
    o.close()
    if len(erreurs) > 0:
        e = open(os.path.join(dossier_sortie, "erreurs.txt"), "w", encoding="utf-8")
        for x in erreurs:
            e.write(x + "\n")
        e.close()
        print(str(len(erreurs)) + " erreur(s), voir erreurs.txt")
        return 1
    print("Import OK : " + str(resultat["lignes_valides"]) + " lignes")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage : python import_tms.py lot.csv dossier_sortie")
        sys.exit(2)
    sys.exit(run(sys.argv[1], sys.argv[2]))
