# Équipe 4 · Intégration des flux

**Groupe 2** · Mardi 15 décembre 2026 · Profils : Ingénieur intégration, Ingénieur intégration

Le WMS dit qu'une commande est partie, le TMS dit autre chose. Vous êtes ceux qu'on appelle pour trancher.

Toutes les données sont fictives. Lancez toujours les tests depuis le sous-dossier concerné avec `python -m unittest discover -v`.

## Votre fil rouge de la journée

| Heure | Atelier | Ce que vous faites dans ce dossier |
|---|---|---|
| 9 h 00 | Claude Code dans Claude Desktop | Faites expliquer `refacto/mapping_edi.py` par Claude et vérifiez sa réponse dans le code |
| 9 h 30 | Claude Code dans VS Code | Même question à deux modèles, comparez, choisissez |
| 10 h 10 | Vibe coding sécurisé | Transformez la demande vague ci-dessous en consigne vérifiable, en mode Plan |
| 11 h 10 | Incident GitLab | Atelier commun : `incident-livraisons-doublons/` |
| 13 h 30 | Refactorisation | `refacto/` |
| 14 h 25 | Skills, sous-agents, MCP, plugins | Adaptez la skill de revue à votre métier |
| 15 h 20 | Prototype | `prototype/` |
| 16 h 35 | Démonstration | Trois minutes, une preuve, une proposition de Claude vérifiée ou corrigée |

## 10 h 10 · La demande vague

> « Compare le WMS et le TMS. »

En mode **Plan**, sans écrire de code, faites produire par Claude une consigne vérifiable avec la structure COCHE-TM (voir `docs/fiche-prompts.md`). Comparez avec `prototype/rapprochement.py` : c'est le contrat que vous construirez à 15 h 20.

## 13 h 30 · Refactorisation · Conversion du fichier statuts transporteur vers le format interne

Le script convertit le CSV « à la française » d'un transporteur en événements JSON ISO 8601. Table de correspondance, conversion de date et rejets sont codés en ligne dans une seule fonction.

**Objectif.** Sortir la table de correspondance des statuts, la conversion de date et la construction de l'événement dans des fonctions séparées. Rejets et sorties identiques.

**Attention.** Le fuseau +01:00 est écrit en dur : faux en été. Ne le corrigez pas pendant la refactorisation. Écrivez le test qui prouve le bug et décrivez-le dans la MR.

Étapes :
1. `cd groupe2-15-decembre/equipe-4-integration-flux/refacto && python -m unittest discover -v` : les tests sont verts au départ.
2. Ajoutez un test qui documente un comportement existant non couvert.
3. Demandez un plan en petites étapes. Validez-le avant toute modification.
4. Après chaque étape, relancez les tests.
5. Un commit pour la refactorisation, distinct du correctif de l'incident du matin.

## 14 h 25 · Skill de revue métier

Copiez `.claude/skills/revue-mr/` vers `.claude/skills/revue-flux/` et adaptez la grille : identifiants normalisés, sommes vérifiées, chaque écart rapporté avec les deux valeurs.

Puis demandez au sous-agent `relecteur` un second avis sur votre diff, et vérifiez au moins un de ses constats dans le code.

Plugin à regarder : oh-my-claudecode pour faire relire le rapprochement par un second agent.

## 15 h 20 · Prototype · Rapprochement commandes WMS et expéditions TMS

**Besoin.** Rapprocher les commandes du WMS et les expéditions du TMS pour trouver les commandes oubliées, les écarts de colis et les expéditions inconnues.

Le contrat est dans `prototype/rapprochement.py`. Le test d'acceptation `prototype/test_acceptation.py` est rouge au départ. Il doit passer au vert sans être modifié. Vous pouvez ajouter vos propres tests.

Cas pièges à ne pas rater : commande en plusieurs expéditions, identifiant mal formaté.

**Bonus.** Exportez les écarts en CSV pour l'exploitation et ajoutez un test sur un fichier TMS vide.

## Pipeline GitLab

Les jobs `g2-e4-refacto` et `g2-e4-prototype` se lancent dès que votre branche modifie ce dossier. Préfixe de branche : `g2-e4/`.
