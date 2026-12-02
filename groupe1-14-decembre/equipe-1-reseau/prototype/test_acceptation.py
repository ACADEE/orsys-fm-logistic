import unittest
from datetime import datetime
from pathlib import Path

from equipements_hors_ligne import equipements_hors_ligne

JOURNAL = str(Path(__file__).parent / "donnees" / "supervision.log")
MAINTENANT = datetime(2026, 12, 14, 8, 0)


class AcceptationTests(unittest.TestCase):
    def setUp(self):
        self.resultat = equipements_hors_ligne(JOURNAL, MAINTENANT, 15)

    def test_trois_equipements_au_dela_de_15_minutes(self):
        self.assertEqual(
            [e["equipement"] for e in self.resultat],
            ["SW-ECO-01", "AP-LYO-QUAI-01", "AP-FON-QUAI-01"],
        )

    def test_detail_de_la_panne_la_plus_longue(self):
        self.assertEqual(
            self.resultat[0],
            {"site": "ECOUEN-03", "equipement": "SW-ECO-01", "ip": "10.16.0.1", "minutes_hors_ligne": 55},
        )

    def test_equipement_qui_a_flappe_repart_de_la_derniere_panne(self):
        self.assertEqual(self.resultat[2]["minutes_hors_ligne"], 20)

    def test_equipement_revenu_en_ligne_et_panne_recente_exclus(self):
        noms = [e["equipement"] for e in self.resultat]
        self.assertNotIn("SCAN-LYO-007", noms)
        self.assertNotIn("SW-STP-01", noms)


if __name__ == "__main__":
    unittest.main()
