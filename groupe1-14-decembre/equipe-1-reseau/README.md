# Équipe 1 · Réseau entrepôts

**Groupe 1** · Lundi 14 décembre 2026 · Profils : Ingénieur systèmes et réseaux, Ingénieur solutions réseaux

Vous gérez le réseau de quatre entrepôts fictifs. Votre outil d'inventaire et votre supervision produisent des fichiers que personne n'exploite vraiment.

Toutes les données sont fictives. Lancez toujours les tests depuis le sous-dossier concerné avec `python -m unittest discover -v`.

## Votre fil rouge de la journée

| Heure | Atelier | Ce que vous faites dans ce dossier |
|---|---|---|
| 9 h 00 | Claude Code dans Claude Desktop | Faites expliquer `refacto/inventaire_reseau.py` par Claude et vérifiez sa réponse dans le code |
| 9 h 30 | Claude Code dans VS Code | Même question à deux modèles, comparez, choisissez |
| 10 h 10 | Vibe coding sécurisé | Transformez la demande vague ci-dessous en consigne vérifiable, en mode Plan |
| 11 h 10 | Incident GitLab | Atelier commun : `incident-livraisons-doublons/` |
| 13 h 30 | Refactorisation | `refacto/` |
| 14 h 25 | Skills, sous-agents, MCP, plugins | Adaptez la skill de revue à votre métier |
| 15 h 20 | Prototype | `prototype/` |
| 16 h 35 | Démonstration | Trois minutes, une preuve, une proposition de Claude vérifiée ou corrigée |

## 10 h 10 · La demande vague

> « Fais-moi un script qui surveille le réseau des entrepôts. »

En mode **Plan**, sans écrire de code, faites produire par Claude une consigne vérifiable avec la structure COCHE-TM (voir `docs/fiche-prompts.md`). Comparez avec `prototype/equipements_hors_ligne.py` : c'est le contrat que vous construirez à 15 h 20.

## 13 h 30 · Refactorisation · Contrôle de l'inventaire réseau des entrepôts

Le script lit l'export d'inventaire (switchs, bornes wifi, scanners), contrôle les adresses IP, les doublons et les versions de firmware. Validation, règles et rapport sont mélangés dans une seule boucle.

**Objectif.** Séparer lecture du fichier, validation des adresses IP, règles de firmware (dans une table par type) et production du rapport. Le rapport doit rester identique au caractère près.

**Attention.** Le module standard ipaddress est tentant, mais il ne réagit pas comme le code actuel sur certaines adresses (zéros en tête, espaces). Écrivez d'abord le test qui le prouve, puis décidez.

Étapes :
1. `cd groupe1-14-decembre/equipe-1-reseau/refacto && python -m unittest discover -v` : les tests sont verts au départ.
2. Ajoutez un test qui documente un comportement existant non couvert.
3. Demandez un plan en petites étapes. Validez-le avant toute modification.
4. Après chaque étape, relancez les tests.
5. Un commit pour la refactorisation, distinct du correctif de l'incident du matin.

## 14 h 25 · Skill de revue métier

Copiez `.claude/skills/revue-mr/` vers `.claude/skills/revue-reseau/` et adaptez la grille : aucune adresse IP ni identifiant d'équipement réel en dur, timeouts explicites, aucune commande qui modifie un équipement.

Puis demandez au sous-agent `relecteur` un second avis sur votre diff, et vérifiez au moins un de ses constats dans le code.

Plugin à regarder : chrome-devtools-mcp pour inspecter une interface web d'administration de test, jamais un équipement en production.

## 15 h 20 · Prototype · Équipements réseau hors ligne depuis trop longtemps

**Besoin.** Lister les équipements réseau des entrepôts hors ligne depuis plus de 15 minutes, à partir du journal de supervision.

Le contrat est dans `prototype/equipements_hors_ligne.py`. Le test d'acceptation `prototype/test_acceptation.py` est rouge au départ. Il doit passer au vert sans être modifié. Vous pouvez ajouter vos propres tests.

Cas pièges à ne pas rater : équipement qui « flappe », panne récente, équipement revenu.

**Bonus.** Ajoutez une option --site pour filtrer le rapport, puis demandez au sous-agent relecteur de casser votre option.

## Pipeline GitLab

Les jobs `g1-e1-refacto` et `g1-e1-prototype` se lancent dès que votre branche modifie ce dossier. Préfixe de branche : `g1-e1/`.
