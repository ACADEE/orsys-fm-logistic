# Équipe 3 · Intégration et données

**Groupe 2** · Mardi 15 décembre 2026 · Profils : Ingénieur intégration, Ingénieure intégration

La base de suivi accumule des événements rejoués et des événements rattachés à des expéditions qui n'existent pas. Les tableaux de bord mentent.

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

> « Nettoie la base de suivi. »

En mode **Plan**, sans écrire de code, faites produire par Claude une consigne vérifiable avec la structure COCHE-TM (voir `docs/fiche-prompts.md`). Comparez avec `prototype/controle_base.py` : c'est le contrat que vous construirez à 15 h 20.

## 13 h 30 · Refactorisation · Script d'import TMS

Le script lit un lot d'expéditions, valide chaque ligne, calcule une synthèse par transporteur et écrit synthese.json et erreurs.txt. Tout tient dans une seule fonction de 60 lignes avec des variables globales.

**Objectif.** Séparer lecture du lot, validation d'une ligne, agrégation par transporteur et écriture des fichiers. Supprimer les variables globales. Sorties, messages et codes retour identiques.

**Attention.** « Nettoie la base » est une demande dangereuse : Claude ne doit rien supprimer. Le prototype lit, il ne modifie jamais.

Étapes :
1. `cd groupe2-15-decembre/equipe-3-integration-donnees/refacto && python -m unittest discover -v` : les tests sont verts au départ.
2. Ajoutez un test qui documente un comportement existant non couvert.
3. Demandez un plan en petites étapes. Validez-le avant toute modification.
4. Après chaque étape, relancez les tests.
5. Un commit pour la refactorisation, distinct du correctif de l'incident du matin.

## 14 h 25 · Skill de revue métier

Copiez `.claude/skills/revue-mr/` vers `.claude/skills/revue-sql/` et adaptez la grille : requêtes en lecture, paramètres liés plutôt que concaténation, pas de SELECT *, aucune instruction DELETE ou UPDATE.

Puis demandez au sous-agent `relecteur` un second avis sur votre diff, et vérifiez au moins un de ses constats dans le code.

Plugin à regarder : Le connecteur MCP de démonstration du dépôt : comparez sa réponse avec votre requête SQL.

## 15 h 20 · Prototype · Doublons et événements orphelins dans la base de suivi

**Besoin.** Identifier en SQL les événements rejoués en double et les événements sans expédition associée dans une base SQLite fictive.

Le contrat est dans `prototype/controle_base.py`. Le test d'acceptation `prototype/test_acceptation.py` est rouge au départ. Il doit passer au vert sans être modifié. Vous pouvez ajouter vos propres tests.

Cas pièges à ne pas rater : même identifiant chez deux transporteurs, casse des identifiants.

**Bonus.** Proposez la contrainte UNIQUE(carrier_id, event_id) et le script de migration, testés sur une copie en mémoire, sans jamais l'appliquer.

## Pipeline GitLab

Les jobs `g2-e3-refacto` et `g2-e3-prototype` se lancent dès que votre branche modifie ce dossier. Préfixe de branche : `g2-e3/`.
