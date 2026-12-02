import unittest
from pathlib import Path

from indicateurs_mr import indicateurs, rapport_markdown

FICHIER = str(Path(__file__).parent / "donnees" / "merge_requests.csv")


class AcceptationTests(unittest.TestCase):
    def setUp(self):
        self.ind = indicateurs(FICHIER)

    def test_equipes_triees(self):
        self.assertEqual(list(self.ind), ["DEV", "INFRA", "INTEGRATION"])

    def test_indicateurs_equipe_dev(self):
        self.assertEqual(
            self.ind["DEV"],
            {"nb_mr": 10, "delai_median_heures": 56.0, "taux_pipeline_vert": 70.0, "mr_sans_relecture": ["MR-111", "MR-123"]},
        )

    def test_mr_ouverte_sans_relecteur_non_comptee(self):
        self.assertEqual(self.ind["INTEGRATION"]["mr_sans_relecture"], [])

    def test_rapport_markdown_une_ligne_par_equipe(self):
        lignes = [l for l in rapport_markdown(self.ind).splitlines() if l.startswith("|")]
        self.assertEqual(len(lignes), 5)
        self.assertIn("MR-104", rapport_markdown(self.ind))


if __name__ == "__main__":
    unittest.main()
