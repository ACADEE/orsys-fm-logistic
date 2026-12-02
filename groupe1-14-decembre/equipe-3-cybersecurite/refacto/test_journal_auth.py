"""Tests de caractérisation : ils figent le comportement ACTUEL du script.

Attention : le comportement actuel contient des défauts de sécurité.
La refactorisation les conserve. Leur correction fait l'objet d'un commit séparé,
avec mise à jour explicite de ces tests.
"""
import unittest
from pathlib import Path

import journal_auth

JOURNAL = str(Path(__file__).parent / "donnees" / "portail_wms_extrait.log")


class JournalAuthTests(unittest.TestCase):
    def setUp(self):
        self.sortie = journal_auth.analyser(JOURNAL)

    def test_compteurs_par_utilisateur_tries(self):
        self.assertEqual(
            self.sortie[:3],
            [
                "admin : 0 succès, 2 échec(s)",
                "jdupont : 1 succès, 0 échec(s)",
                "mmartin : 1 succès, 1 échec(s)",
            ],
        )

    def test_lignes_hors_auth_et_corrompues_ignorees(self):
        self.assertEqual(len(self.sortie), 7)

    def test_les_echecs_bruts_suivent_l_entete_siem(self):
        self.assertTrue(self.sortie[3].startswith("--- échecs bruts envoyés au SIEM"))
        self.assertTrue(self.sortie[4].startswith("2026-12-14T08:01:10 auth user=mmartin"))


if __name__ == "__main__":
    unittest.main()
