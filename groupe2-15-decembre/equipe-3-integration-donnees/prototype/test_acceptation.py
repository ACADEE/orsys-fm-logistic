import sqlite3
import unittest
from pathlib import Path

from controle_base import doublons, orphelins

SQL = (Path(__file__).parent / "donnees" / "logistique.sql").read_text(encoding="utf-8")


class AcceptationTests(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
        self.conn.executescript(SQL)

    def tearDown(self):
        self.conn.close()

    def test_doublons_par_couple_transporteur_evenement(self):
        self.assertEqual(doublons(self.conn), [("GEO", "EVT-0011", 2), ("RHE", "EVT-0004", 3)])

    def test_meme_identifiant_chez_deux_transporteurs_n_est_pas_un_doublon(self):
        self.assertNotIn("EVT-0006", [d[1] for d in doublons(self.conn)])

    def test_orphelins(self):
        self.assertEqual(
            orphelins(self.conn),
            [(48, "GEO", "EVT-9001", "EXP-9999"), (49, "RHE", "EVT-9002", "exp-8003")],
        )


if __name__ == "__main__":
    unittest.main()
