import csv
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

from colis_stagnants import colis_stagnants, ecrire_csv

DONNEES = str(Path(__file__).parent / "donnees" / "evenements_colis.csv")
MAINTENANT = datetime(2026, 12, 14, 9, 0)


class AcceptationTests(unittest.TestCase):
    def setUp(self):
        self.resultat = colis_stagnants(DONNEES, MAINTENANT, 48)
        self.ids = [c["shipment_id"] for c in self.resultat]

    def test_quinze_colis_stagnent_plus_de_48_heures(self):
        self.assertEqual(len(self.resultat), 15)

    def test_le_plus_ancien_en_premier(self):
        self.assertEqual(
            self.resultat[0],
            {"shipment_id": "EXP-7038", "site": "FONTAINE-02", "dernier_statut": "CREATED", "heures_sans_mouvement": 143},
        )

    def test_pile_48_heures_n_est_pas_au_dela(self):
        self.assertNotIn("EXP-7901", self.ids)
        self.assertIn("EXP-7902", self.ids)

    def test_colis_termines_exclus(self):
        for termine in ("EXP-7903", "EXP-7905"):
            self.assertNotIn(termine, self.ids)

    def test_dernier_evenement_par_date_et_pas_par_ordre_du_fichier(self):
        self.assertNotIn("EXP-7904", self.ids)

    def test_export_csv(self):
        chemin = Path(tempfile.mkdtemp()) / "stagnants.csv"
        ecrire_csv(self.resultat, str(chemin))
        with open(chemin, encoding="utf-8") as f:
            lignes = list(csv.DictReader(f, delimiter=";"))
        self.assertEqual(len(lignes), 15)
        self.assertEqual(lignes[0]["shipment_id"], "EXP-7038")


if __name__ == "__main__":
    unittest.main()
