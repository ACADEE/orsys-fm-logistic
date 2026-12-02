# Équipe 5 · Pilotage de l'ingénierie

**Groupe 2** · Mardi 15 décembre 2026 · Profils : IT Manager, Responsable ingénierie

Vous déciderez demain comment vos équipes utilisent Claude Code. Aujourd'hui, vous le pratiquez, et vous en tirez les règles du jeu.

Toutes les données sont fictives. Lancez toujours les tests depuis le sous-dossier concerné avec `python -m unittest discover -v`.

## Votre fil rouge de la journée

| Heure | Atelier | Ce que vous faites dans ce dossier |
|---|---|---|
| 9 h 00 | Claude Code dans Claude Desktop | Faites expliquer `refacto/rapport_kpi.py` par Claude et vérifiez sa réponse dans le code |
| 9 h 30 | Claude Code dans VS Code | Même question à deux modèles, comparez, choisissez |
| 10 h 10 | Vibe coding sécurisé | Transformez la demande vague ci-dessous en consigne vérifiable, en mode Plan |
| 11 h 10 | Incident GitLab | Atelier commun : `incident-livraisons-doublons/` |
| 13 h 30 | Refactorisation | `refacto/` |
| 14 h 25 | Skills, sous-agents, MCP, plugins | Adaptez la skill de revue à votre métier |
| 15 h 20 | Prototype | `prototype/` |
| 16 h 35 | Démonstration | Trois minutes, une preuve, une proposition de Claude vérifiée ou corrigée |

## 10 h 10 · La demande vague

> « Fais-moi un tableau de bord de l'équipe. »

En mode **Plan**, sans écrire de code, faites produire par Claude une consigne vérifiable avec la structure COCHE-TM (voir `docs/fiche-prompts.md`). Comparez avec `prototype/indicateurs_mr.py` : c'est le contrat que vous construirez à 15 h 20.

## 13 h 30 · Refactorisation · Indicateurs hebdomadaires de ponctualité par site

Le script calcule la ponctualité par site pour le comité du lundi. Les compteurs sont stockés dans des listes indexées [0..3] et le tableau Markdown est construit à la main.

**Objectif.** Remplacer les listes indexées [0..3] par une structure nommée, séparer calcul et mise en forme. Tableau Markdown identique au caractère près.

**Attention.** Une division par zéro existe sur le total si aucune livraison n'a eu lieu. Prouvez-la par un test, puis décidez si c'est un correctif à part.

Étapes :
1. `cd groupe2-15-decembre/equipe-5-pilotage/refacto && python -m unittest discover -v` : les tests sont verts au départ.
2. Ajoutez un test qui documente un comportement existant non couvert.
3. Demandez un plan en petites étapes. Validez-le avant toute modification.
4. Après chaque étape, relancez les tests.
5. Un commit pour la refactorisation, distinct du correctif de l'incident du matin.

## 14 h 25 · Skill de revue métier

Copiez `.claude/skills/revue-mr/` vers `.claude/skills/revue-gouvernance/` et adaptez la grille : règles d'équipe respectées (CLAUDE.md, permissions, pas de push sans relecture), traçabilité de la décision.

Puis demandez au sous-agent `relecteur` un second avis sur votre diff, et vérifiez au moins un de ses constats dans le code.

Plugin à regarder : La politique d'approbation de /ship (approvals.yml) : quelles MR une IA peut-elle approuver chez vous ?

## 15 h 20 · Prototype · Indicateurs de pilotage des merge requests

**Besoin.** Produire pour le comité un tableau par équipe : délai médian de fusion, part de pipelines verts, MR fusionnées sans relecture.

Le contrat est dans `prototype/indicateurs_mr.py`. Le test d'acceptation `prototype/test_acceptation.py` est rouge au départ. Il doit passer au vert sans être modifié. Vous pouvez ajouter vos propres tests.

Cas pièges à ne pas rater : MR encore ouvertes, médiane sur les seules MR fusionnées.

**Bonus.** Rédigez le CLAUDE.md d'équipe FM et le fichier .claude/settings.json de permissions que vous déploieriez, puis suivez un long traitement depuis votre téléphone avec Remote Control.

## Pipeline GitLab

Les jobs `g2-e5-refacto` et `g2-e5-prototype` se lancent dès que votre branche modifie ce dossier. Préfixe de branche : `g2-e5/`.
