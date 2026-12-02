"""Conversion du fichier statuts du transporteur TRANSALP (fictif) vers le format interne.

Le transporteur envoie un CSV « à la française ». Le flux interne attend du JSON ISO 8601.
Usage : python mapping_edi.py fichier.csv > evenements.json
"""
import sys, json

def convertir(chemin, transporteur="TRANSALP"):
    out = []
    rejets = []
    f = open(chemin, encoding="utf-8")
    entete = f.readline()
    num = 1
    for ligne in f:
        num += 1
        c = ligne.rstrip("\n").split(";")
        if c[0] == "":
            rejets.append({"ligne": num, "raison": "numéro d'expédition vide"})
            continue
        s = c[1]
        if s == "ENL":
            st = "PICKED_UP"
        elif s == "ENC":
            st = "IN_TRANSIT"
        elif s == "LIV":
            st = "DELIVERED"
        elif s == "RET":
            st = "RETURNED"
        else:
            rejets.append({"ligne": num, "raison": "code statut inconnu " + s})
            continue
        d = c[2]
        if "/" in d:
            j, m, a = d.split("/")
            iso = a + "-" + m + "-" + j + "T" + c[3] + ":00+01:00"
        else:
            rejets.append({"ligne": num, "raison": "date au mauvais format " + d})
            continue
        e = {"carrier_id": transporteur, "event_id": transporteur + "-" + c[0] + "-" + s + "-" + d.replace("/", "") + c[3].replace(":", ""),
             "shipment_id": c[0], "status": st, "event_time": iso, "city": c[4].upper()}
        if len(c) > 5 and c[5] != "":
            e["comment"] = c[5]
        out.append(e)
    f.close()
    return {"evenements": out, "rejets": rejets}

if __name__ == "__main__":
    print(json.dumps(convertir(sys.argv[1]), ensure_ascii=False, indent=2))
