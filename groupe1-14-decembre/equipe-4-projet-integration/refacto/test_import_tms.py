"""Tests de caractérisation : ils figent le comportement ACTUEL du script.

Ils doivent rester verts avant, pendant et après la refactorisation.
"""
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

import import_tms

DONNEES = Path(__file__).parent / "donnees"


def lancer(nom_fichier):
    sortie = Path(tempfile.mkdtemp())
    with redirect_stdout(StringIO()) as console:
        code = import_tms.run(str(DONNEES / nom_fichier), str(sortie))
    return code, sortie, console.getvalue()


class ImportTmsTests(unittest.TestCase):
    def test_lot_propre_renvoie_0_et_ecrit_la_synthese(self):
        code, sortie, console = lancer("lot_propre.csv")
        self.assertEqual(code, 0)
        self.assertIn("Import OK : 2 lignes", console)
        synthese = json.loads((sortie / "synthese.json").read_text(encoding="utf-8"))
        self.assertEqual(synthese["poids_total_kg"], 15.5)
        self.assertFalse((sortie / "erreurs.txt").exists())

    def test_lot_avec_erreurs_renvoie_1_et_liste_les_erreurs(self):
        code, sortie, _ = lancer("lot_2026-12-10.csv")
        self.assertEqual(code, 1)
        erreurs = (sortie / "erreurs.txt").read_text(encoding="utf-8").splitlines()
        self.assertEqual(
            erreurs,
            [
                "ligne 5 : statut inconnu LOST",
                "ligne 6 : champ weight_kg manquant",
                "ligne 7 : poids négatif ou nul",
                "ligne 8 : poids illisible abc",
                "ligne 9 : champ carrier_id manquant",
            ],
        )

    def test_transporteurs_regroupes_sans_tenir_compte_de_la_casse(self):
        _, sortie, _ = lancer("lot_2026-12-10.csv")
        synthese = json.loads((sortie / "synthese.json").read_text(encoding="utf-8"))
        self.assertEqual(
            synthese["par_transporteur"]["GEODIS-FICTIF"],
            {"expeditions": 3, "livrees": 1, "poids_kg": 22.25},
        )

    def test_fichier_absent_renvoie_2(self):
        with redirect_stdout(StringIO()):
            self.assertEqual(import_tms.run("absent.csv", tempfile.mkdtemp()), 2)


if __name__ == "__main__":
    unittest.main()
