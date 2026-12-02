import unittest
from pathlib import Path

from alertes_auth import alertes

JOURNAL = str(Path(__file__).parent / "donnees" / "portail_wms_auth.log")


class AcceptationTests(unittest.TestCase):
    def setUp(self):
        self.resultat = alertes(JOURNAL)

    def test_force_brute_sur_admin(self):
        self.assertEqual(
            self.resultat[0],
            {"type": "FORCE_BRUTE", "debut": "2026-12-14T09:12:00", "ip": "203.0.113.66", "utilisateur": "admin"},
        )

    def test_une_seule_alerte_force_brute(self):
        self.assertEqual([a["type"] for a in self.resultat].count("FORCE_BRUTE"), 1)

    def test_echecs_etales_sur_une_heure_sans_alerte(self):
        self.assertNotIn("198.51.100.20", [a["ip"] for a in self.resultat])

    def test_compte_probablement_compromis(self):
        self.assertIn(
            {"type": "SUCCES_APRES_ECHECS", "debut": "2026-12-14T10:06:00", "ip": "198.51.100.77", "utilisateur": "lbernard"},
            self.resultat,
        )

    def test_trois_alertes_au_total_dans_l_ordre(self):
        self.assertEqual(len(self.resultat), 3)
        self.assertEqual([a["debut"] for a in self.resultat], sorted(a["debut"] for a in self.resultat))


if __name__ == "__main__":
    unittest.main()
