# Équipe 1 · Développement

**Groupe 2** · Mardi 15 décembre 2026 · Profils : Ingénieur développement, Ingénieure développement

Vous êtes les développeurs de l'équipe. On attend de vous du code typé, testé et livrable, pas seulement un script qui marche.

Toutes les données sont fictives. Lancez toujours les tests depuis le sous-dossier concerné avec `python -m unittest discover -v`.

## Votre fil rouge de la journée

| Heure | Atelier | Ce que vous faites dans ce dossier |
|---|---|---|
| 9 h 00 | Claude Code dans Claude Desktop | Faites expliquer `refacto/import_tms.py` par Claude et vérifiez sa réponse dans le code |
| 9 h 30 | Claude Code dans VS Code | Même question à deux modèles, comparez, choisissez |
| 10 h 10 | Vibe coding sécurisé | Transformez la demande vague ci-dessous en consigne vérifiable, en mode Plan |
| 11 h 10 | Incident GitLab | Atelier commun : `incident-livraisons-doublons/` |
| 13 h 30 | Refactorisation | `refacto/` |
| 14 h 25 | Skills, sous-agents, MCP, plugins | Adaptez la skill de revue à votre métier |
| 15 h 20 | Prototype | `prototype/` |
| 16 h 35 | Démonstration | Trois minutes, une preuve, une proposition de Claude vérifiée ou corrigée |

## 10 h 10 · La demande vague

> « Fais un export des colis bloqués. »

En mode **Plan**, sans écrire de code, faites produire par Claude une consigne vérifiable avec la structure COCHE-TM (voir `docs/fiche-prompts.md`). Comparez avec `prototype/colis_stagnants.py` : c'est le contrat que vous construirez à 15 h 20.

## 13 h 30 · Refactorisation · Script d'import TMS

Le script lit un lot d'expéditions, valide chaque ligne, calcule une synthèse par transporteur et écrit synthese.json et erreurs.txt. Tout tient dans une seule fonction de 60 lignes avec des variables globales.

**Objectif.** Transformer le script en petit module typé : une dataclass pour la ligne, des fonctions pures pour valider et agréger, un point d'entrée argparse. Sorties, messages et codes retour identiques.

**Attention.** Lancez deux sessions Claude en parallèle (une par développeur) sur deux worktrees git, puis comparez les deux refactorisations.

Étapes :
1. `cd groupe2-15-decembre/equipe-1-developpement/refacto && python -m unittest discover -v` : les tests sont verts au départ.
2. Ajoutez un test qui documente un comportement existant non couvert.
3. Demandez un plan en petites étapes. Validez-le avant toute modification.
4. Après chaque étape, relancez les tests.
5. Un commit pour la refactorisation, distinct du correctif de l'incident du matin.

## 14 h 25 · Skill de revue métier

Copiez `.claude/skills/revue-mr/` vers `.claude/skills/revue-dev/` et adaptez la grille : typage, nommage, fonctions courtes, tests unitaires des cas limites.

Puis demandez au sous-agent `relecteur` un second avis sur votre diff, et vérifiez au moins un de ses constats dans le code.

Plugin à regarder : oh-my-claudecode (équipe d'agents) et la commande /ship pour enchaîner commit, MR et revue.

## 15 h 20 · Prototype · Colis dont le statut stagne au-delà d'un seuil

**Besoin.** Générer un CSV des colis non livrés sans nouvel événement depuis plus de 48 heures, pour que les sites relancent les transporteurs.

Le contrat est dans `prototype/colis_stagnants.py`. Le test d'acceptation `prototype/test_acceptation.py` est rouge au départ. Il doit passer au vert sans être modifié. Vous pouvez ajouter vos propres tests.

Cas pièges à ne pas rater : pile 48 h, colis terminés, fichier dans le désordre.

**Bonus.** Ajoutez une interface en ligne de commande au prototype (--seuil, --sortie) avec ses tests, et une MR qui passe la skill revue-mr sans aucun « À CORRIGER ».

## Pipeline GitLab

Les jobs `g2-e1-refacto` et `g2-e1-prototype` se lancent dès que votre branche modifie ce dossier. Préfixe de branche : `g2-e1/`.
