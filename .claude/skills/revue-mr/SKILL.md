---
name: revue-mr
description: Relit le diff d'une branche avant merge request selon la grille FM Logistic (périmètre, tests, données, sécurité, lisibilité). À utiliser avant tout commit ou ouverture de MR, ou quand on demande « relis mon diff ».
---

# Revue de merge request

Tu relis un changement AVANT qu'il parte en merge request. Tu ne modifies aucun fichier.

## Étapes

1. Lance `git diff main...HEAD --stat` puis `git diff main...HEAD`.
2. Lance les tests du dossier concerné avec `python -m unittest discover -v`. Note le résultat exact.
3. Passe la grille ci-dessous. Pour chaque ligne, réponds OK, À CORRIGER ou NON APPLICABLE, avec le fichier et la ligne.
4. Termine par un verdict : PRÊT POUR MR ou À REPRENDRE, et la liste des actions dans l'ordre.

## Grille

| # | Contrôle |
|---|---|
| 1 | Le diff ne touche que les fichiers nécessaires à la demande |
| 2 | Les tests existants sont intacts (aucune assertion supprimée ou affaiblie) |
| 3 | Chaque règle métier ajoutée a au moins un test |
| 4 | Les tests passent localement, avec la même commande que le pipeline |
| 5 | Aucune donnée réelle, aucun secret, aucun jeton, aucune adresse de production |
| 6 | Les messages d'erreur restent exploitables par l'exploitation |
| 7 | Le code se lit sans l'auteur : noms clairs, fonctions courtes |
| 8 | Le message de commit dit le pourquoi, pas seulement le quoi |

## Règles

- Cite le code au lieu de le paraphraser.
- Si un contrôle demande une vérification que tu n'as pas faite, écris « non vérifié » plutôt que OK.
