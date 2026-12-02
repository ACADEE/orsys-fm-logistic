"""Contrôle de l'inventaire réseau des entrepôts (données fictives).

Lit l'export CSV de l'outil d'inventaire et produit un rapport d'anomalies.
Usage : python inventaire_reseau.py inventaire.csv
"""
import csv, sys

def go(fichier):
    lignes = list(csv.DictReader(open(fichier, encoding="utf-8"), delimiter=";"))
    vus = {}
    rapport = []
    nb = {"switch": 0, "borne_wifi": 0, "scanner": 0}
    for i in range(len(lignes)):
        l = lignes[i]
        h = l["hostname"]
        # adresse IP
        ip = l["ip"].strip()
        if ip == "":
            rapport.append("[IP] " + h + " : adresse absente")
        else:
            p = ip.split(".")
            bad = False
            if len(p) != 4:
                bad = True
            else:
                for x in p:
                    if not x.isdigit() or int(x) > 255:
                        bad = True
            if bad:
                rapport.append("[IP] " + h + " : adresse invalide " + ip)
            else:
                if ip in vus:
                    rapport.append("[DOUBLON] " + h + " : " + ip + " déjà utilisée par " + vus[ip])
                else:
                    vus[ip] = h
        # firmware minimum par type
        t = l["type"]
        if t == "switch":
            nb["switch"] = nb["switch"] + 1
            v = l["firmware"].split(".")
            if int(v[0]) < 17:
                rapport.append("[FIRMWARE] " + h + " : " + l["firmware"] + " < 17.0 (switch)")
        elif t == "borne_wifi":
            nb["borne_wifi"] = nb["borne_wifi"] + 1
            v = l["firmware"].split(".")
            if int(v[0]) < 8 or (int(v[0]) == 8 and int(v[1]) < 10):
                rapport.append("[FIRMWARE] " + h + " : " + l["firmware"] + " < 8.10 (borne_wifi)")
        elif t == "scanner":
            nb["scanner"] = nb["scanner"] + 1
        else:
            rapport.append("[TYPE] " + h + " : type non géré " + t)
    rapport.append("Total : %d switch, %d bornes wifi, %d scanners" % (nb["switch"], nb["borne_wifi"], nb["scanner"]))
    return rapport

if __name__ == "__main__":
    for ligne in go(sys.argv[1]):
        print(ligne)
