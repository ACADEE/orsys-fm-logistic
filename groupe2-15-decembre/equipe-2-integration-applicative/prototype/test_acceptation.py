import unittest
from pathlib import Path

from lots_en_echec import lots_en_echec

JOURNAL = str(Path(__file__).parent / "donnees" / "import_tms.log")


class AcceptationTests(unittest.TestCase):
    def setUp(self):
        self.resultat = lots_en_echec(JOURNAL)

    def test_quatre_lots_en_echec_dans_l_ordre(self):
        self.assertEqual([l["lot"] for l in self.resultat], ["LOT-0002", "LOT-0003", "LOT-0004", "LOT-0005"])

    def test_motif_de_la_premiere_erreur_et_pas_du_warning(self):
        self.assertEqual(
            self.resultat[0],
            {"lot": "LOT-0002", "transporteur": "TRANSALP-FICTIF", "motif": "champ carrier_id manquant ligne 112"},
        )

    def test_echec_sans_erreur_et_lot_interrompu(self):
        self.assertEqual(self.resultat[1]["motif"], "motif inconnu")
        self.assertEqual(self.resultat[3]["motif"], "lot interrompu")

    def test_lot_termine_ok_malgre_une_erreur(self):
        self.assertNotIn("LOT-0006", [l["lot"] for l in self.resultat])


if __name__ == "__main__":
    unittest.main()
