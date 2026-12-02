"""Prototype : indicateurs de pilotage des merge requests par équipe.

À construire avec Claude Code. Le contrat ci-dessous est fixé par le test d'acceptation.

Règles métier
- nb_mr : toutes les MR de l'équipe, ouvertes ou fusionnées.
- delai_median_heures : médiane (ouverture vers fusion) des seules MR fusionnées, arrondie à 0,1.
- taux_pipeline_vert : part des MR dont le pipeline vaut « success », en %, arrondie à 0,1.
- mr_sans_relecture : MR FUSIONNÉES avec 0 relecteur, dans l'ordre du fichier.
- Les équipes sont triées par ordre alphabétique.
- rapport_markdown produit un tableau Markdown lisible en comité (une ligne par équipe).
"""


def indicateurs(chemin: str) -> dict:
    """Renvoie {equipe: {"nb_mr", "delai_median_heures", "taux_pipeline_vert", "mr_sans_relecture"}}."""
    raise NotImplementedError("À construire avec Claude Code")


def rapport_markdown(indicateurs_par_equipe: dict) -> str:
    raise NotImplementedError("À construire avec Claude Code")
