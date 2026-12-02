import unittest
from pathlib import Path

from rapprochement import rapprocher

D = Path(__file__).parent / "donnees"


class AcceptationTests(unittest.TestCase):
    def setUp(self):
        self.r = rapprocher(str(D / "commandes_wms.csv"), str(D / "expeditions_tms.csv"))

    def test_commandes_sans_expedition(self):
        self.assertEqual(self.r["sans_expedition"], ["CMD-0007", "CMD-0019"])

    def test_ecart_de_colis(self):
        self.assertEqual(self.r["ecarts_colis"], [{"order_id": "CMD-0012", "wms": 6, "tms": 5}])

    def test_expedition_sans_commande(self):
        self.assertEqual(self.r["expeditions_inconnues"], ["EXP-9600"])

    def test_identifiant_mal_formate_rapproche_quand_meme(self):
        self.assertNotIn("CMD-0003", self.r["sans_expedition"])


if __name__ == "__main__":
    unittest.main()
