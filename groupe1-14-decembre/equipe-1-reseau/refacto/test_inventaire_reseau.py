"""Tests de caractérisation : ils figent le comportement ACTUEL du script.

Ils doivent rester verts avant, pendant et après la refactorisation.
"""
import unittest
from pathlib import Path

import inventaire_reseau

INVENTAIRE = str(Path(__file__).parent / "donnees" / "inventaire_entrepots.csv")


class InventaireReseauTests(unittest.TestCase):
    def setUp(self):
        self.rapport = inventaire_reseau.go(INVENTAIRE)

    def test_rapport_complet_dans_l_ordre_du_fichier(self):
        self.assertEqual(
            self.rapport,
            [
                "[FIRMWARE] SW-LYO-02 : 16.12.1 < 17.0 (switch)",
                "[FIRMWARE] AP-FON-QUAI-01 : 8.5.0 < 8.10 (borne_wifi)",
                "[DOUBLON] SCAN-FON-001 : 10.14.0.1 déjà utilisée par SW-FON-01",
                "[IP] SW-ECO-01 : adresse invalide 10.16.0.300",
                "[IP] AP-ECO-QUAI-01 : adresse absente",
                "[TYPE] IMPR-ECO-01 : type non géré imprimante",
                "Total : 4 switch, 3 bornes wifi, 2 scanners",
            ],
        )

    def test_le_total_est_toujours_la_derniere_ligne(self):
        self.assertTrue(self.rapport[-1].startswith("Total : "))


if __name__ == "__main__":
    unittest.main()
