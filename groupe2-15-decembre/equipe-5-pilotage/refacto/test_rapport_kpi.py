"""Tests de caractérisation : ils figent le comportement ACTUEL du script.

Ils doivent rester verts avant, pendant et après la refactorisation.
"""
import unittest
from pathlib import Path

import rapport_kpi

FICHIER = str(Path(__file__).parent / "donnees" / "livraisons_semaine_50.csv")


class RapportKpiTests(unittest.TestCase):
    def setUp(self):
        self.lignes = rapport_kpi.rapport(FICHIER).splitlines()

    def test_une_ligne_par_site_triee_puis_le_total(self):
        self.assertEqual(
            self.lignes[2:],
            [
                "| ECOUEN-03 | 1 | 1 | 0 | 0 | 100.0 % |",
                "| FONTAINE-02 | 3 | 2 | 1 | 0 | 66.7 % |",
                "| LYON-01 | 4 | 2 | 1 | 1 | 66.7 % |",
                "| **Total** | 8 | 5 | 2 | 1 | 71.4 % |",
            ],
        )

    def test_livraison_en_avance_comptee_a_l_heure(self):
        self.assertIn("| FONTAINE-02 | 3 | 2 | 1 | 0 | 66.7 % |", self.lignes)


if __name__ == "__main__":
    unittest.main()
