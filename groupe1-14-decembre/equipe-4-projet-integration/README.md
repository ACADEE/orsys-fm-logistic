# Équipe 4 · Projet et intégration

**Groupe 1** · Lundi 14 décembre 2026 · Profils : Chef de projet, Ingénieur intégration

Un chef de projet et un intégrateur : l'un écrit les critères d'acceptation, l'autre pilote Claude. Les sites veulent savoir chaque matin quels colis sont bloqués.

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

> « Les sites veulent une liste des colis bloqués. »

En mode **Plan**, sans écrire de code, faites produire par Claude une consigne vérifiable avec la structure COCHE-TM (voir `docs/fiche-prompts.md`). Comparez avec `prototype/colis_stagnants.py` : c'est le contrat que vous construirez à 15 h 20.

## 13 h 30 · Refactorisation · Script d'import TMS

Le script lit un lot d'expéditions, valide chaque ligne, calcule une synthèse par transporteur et écrit synthese.json et erreurs.txt. Tout tient dans une seule fonction de 60 lignes avec des variables globales.

**Objectif.** Séparer lecture du lot, validation d'une ligne, agrégation par transporteur et écriture des fichiers. Supprimer les variables globales. Sorties, messages et codes retour identiques.

**Attention.** Le chef de projet relit le plan de Claude AVANT toute modification et vérifie que chaque étape est testable.

Étapes :
1. `cd groupe1-14-decembre/equipe-4-projet-integration/refacto && python -m unittest discover -v` : les tests sont verts au départ.
2. Ajoutez un test qui documente un comportement existant non couvert.
3. Demandez un plan en petites étapes. Validez-le avant toute modification.
4. Après chaque étape, relancez les tests.
5. Un commit pour la refactorisation, distinct du correctif de l'incident du matin.

## 14 h 25 · Skill de revue métier

Copiez `.claude/skills/revue-mr/` vers `.claude/skills/revue-cahier-des-charges/` et adaptez la grille : chaque critère d'acceptation du README a un test, chaque test correspond à un critère.

Puis demandez au sous-agent `relecteur` un second avis sur votre diff, et vérifiez au moins un de ses constats dans le code.

Plugin à regarder : impeccable pour donner à Claude un vocabulaire de design si vous allez jusqu'à la maquette.

## 15 h 20 · Prototype · Colis dont le statut stagne au-delà d'un seuil

**Besoin.** Générer un CSV des colis non livrés sans nouvel événement depuis plus de 48 heures, pour que les sites relancent les transporteurs.

Le contrat est dans `prototype/colis_stagnants.py`. Le test d'acceptation `prototype/test_acceptation.py` est rouge au départ. Il doit passer au vert sans être modifié. Vous pouvez ajouter vos propres tests.

Cas pièges à ne pas rater : pile 48 h, colis terminés, fichier dans le désordre.

**Bonus.** Ajoutez une synthèse Markdown par site pour le point du matin, puis maquettez l'écran de suivi en cinq minutes avec Claude Design.

## Pipeline GitLab

Les jobs `g1-e4-refacto` et `g1-e4-prototype` se lancent dès que votre branche modifie ce dossier. Préfixe de branche : `g1-e4/`.
