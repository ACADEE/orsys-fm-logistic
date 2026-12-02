"""Tests de caractérisation : ils figent le comportement ACTUEL du script.

Ils doivent rester verts avant, pendant et après la refactorisation.
"""
import unittest
from pathlib import Path

import mapping_edi

FICHIER = str(Path(__file__).parent / "donnees" / "transalp_2026-12-15.csv")


class MappingEdiTests(unittest.TestCase):
    def setUp(self):
        self.resultat = mapping_edi.convertir(FICHIER)

    def test_quatre_evenements_convertis(self):
        self.assertEqual(
            [e["status"] for e in self.resultat["evenements"]],
            ["IN_TRANSIT", "DELIVERED", "RETURNED", "PICKED_UP"],
        )

    def test_format_interne_d_un_evenement(self):
        self.assertEqual(
            self.resultat["evenements"][1],
            {
                "carrier_id": "TRANSALP",
                "event_id": "TRANSALP-EXP-3001-LIV-151220261105",
                "shipment_id": "EXP-3001",
                "status": "DELIVERED",
                "event_time": "2026-12-15T11:05:00+01:00",
                "city": "GRENOBLE",
                "comment": "Remis en main propre",
            },
        )

    def test_rejets_avec_numero_de_ligne_et_raison(self):
        self.assertEqual(
            self.resultat["rejets"],
            [
                {"ligne": 5, "raison": "code statut inconnu XXX"},
                {"ligne": 6, "raison": "date au mauvais format 2026-12-15"},
                {"ligne": 8, "raison": "numéro d'expédition vide"},
            ],
        )


if __name__ == "__main__":
    unittest.main()
