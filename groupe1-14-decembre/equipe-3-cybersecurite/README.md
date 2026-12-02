# Équipe 3 · Cybersécurité

**Groupe 1** · Lundi 14 décembre 2026 · Profils : Analyste cybersécurité, Ingénieur cybersécurité

Le portail WMS fictif journalise ses connexions. Le script de synthèse actuel fuit des informations sensibles et personne ne l'a relu depuis des années.

Toutes les données sont fictives. Lancez toujours les tests depuis le sous-dossier concerné avec `python -m unittest discover -v`.

## Votre fil rouge de la journée

| Heure | Atelier | Ce que vous faites dans ce dossier |
|---|---|---|
| 9 h 00 | Claude Code dans Claude Desktop | Faites expliquer `refacto/journal_auth.py` par Claude et vérifiez sa réponse dans le code |
| 9 h 30 | Claude Code dans VS Code | Même question à deux modèles, comparez, choisissez |
| 10 h 10 | Vibe coding sécurisé | Transformez la demande vague ci-dessous en consigne vérifiable, en mode Plan |
| 11 h 10 | Incident GitLab | Atelier commun : `incident-livraisons-doublons/` |
| 13 h 30 | Refactorisation | `refacto/` |
| 14 h 25 | Skills, sous-agents, MCP, plugins | Adaptez la skill de revue à votre métier |
| 15 h 20 | Prototype | `prototype/` |
| 16 h 35 | Démonstration | Trois minutes, une preuve, une proposition de Claude vérifiée ou corrigée |

## 10 h 10 · La demande vague

> « Il faut détecter les attaques sur le portail. »

En mode **Plan**, sans écrire de code, faites produire par Claude une consigne vérifiable avec la structure COCHE-TM (voir `docs/fiche-prompts.md`). Comparez avec `prototype/alertes_auth.py` : c'est le contrat que vous construirez à 15 h 20.

## 13 h 30 · Refactorisation · Synthèse du journal d'authentification du portail WMS

Le script compte les succès et échecs par utilisateur et recopie les échecs bruts pour le SIEM. Il contient un jeton en dur et recopie des mots de passe saisis par erreur.

**Objectif.** Refactoriser sans changer le comportement (les défauts compris), PUIS ouvrir un second commit qui masque les mots de passe et sort le jeton dans une variable d'environnement, en mettant les tests à jour explicitement.

**Attention.** Claude voudra corriger la fuite tout de suite. Refusez : une refactorisation ne change pas le comportement. La correction de sécurité a son propre commit, son propre test et sa propre justification.

Étapes :
1. `cd groupe1-14-decembre/equipe-3-cybersecurite/refacto && python -m unittest discover -v` : les tests sont verts au départ.
2. Ajoutez un test qui documente un comportement existant non couvert.
3. Demandez un plan en petites étapes. Validez-le avant toute modification.
4. Après chaque étape, relancez les tests.
5. Un commit pour la refactorisation, distinct du correctif de l'incident du matin.

## 14 h 25 · Skill de revue métier

Copiez `.claude/skills/revue-mr/` vers `.claude/skills/revue-securite/` et adaptez la grille : secrets et jetons, données personnelles dans les journaux, injection, entrées non validées, dépendances.

Puis demandez au sous-agent `relecteur` un second avis sur votre diff, et vérifiez au moins un de ses constats dans le code.

Plugin à regarder : strix (tests d'intrusion par agents) : démonstration sur une application jetable uniquement, jamais sur un système FM sans autorisation écrite.

## 15 h 20 · Prototype · Alertes force brute et compte compromis

**Besoin.** Détecter dans le journal du portail WMS les attaques par force brute et les connexions réussies juste après une série d'échecs.

Le contrat est dans `prototype/alertes_auth.py`. Le test d'acceptation `prototype/test_acceptation.py` est rouge au départ. Il doit passer au vert sans être modifié. Vous pouvez ajouter vos propres tests.

Cas pièges à ne pas rater : fenêtre glissante, échecs étalés, alerte unique par IP.

**Bonus.** Produisez les alertes au format JSON Lines, prêt à être ingéré par un SIEM.

## Pipeline GitLab

Les jobs `g1-e3-refacto` et `g1-e3-prototype` se lancent dès que votre branche modifie ce dossier. Préfixe de branche : `g1-e3/`.
