# Équipe 2 · Intégration système et cloud

**Groupe 1** · Lundi 14 décembre 2026 · Profils : Ingénieur intégration, Ingénieur intégration système, réseau et cloud

Vous faites tourner les imports nocturnes du TMS. Quand un lot échoue à 2 h du matin, l'astreinte doit comprendre en une minute ce qui s'est passé.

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

> « Il faudrait un truc pour voir les imports qui plantent. »

En mode **Plan**, sans écrire de code, faites produire par Claude une consigne vérifiable avec la structure COCHE-TM (voir `docs/fiche-prompts.md`). Comparez avec `prototype/lots_en_echec.py` : c'est le contrat que vous construirez à 15 h 20.

## 13 h 30 · Refactorisation · Script d'import TMS

Le script lit un lot d'expéditions, valide chaque ligne, calcule une synthèse par transporteur et écrit synthese.json et erreurs.txt. Tout tient dans une seule fonction de 60 lignes avec des variables globales.

**Objectif.** Séparer lecture du lot, validation d'une ligne, agrégation par transporteur et écriture des fichiers. Supprimer les variables globales. Sorties, messages et codes retour identiques.

**Attention.** Le fichier n'est jamais fermé si une exception survient. Signalez-le, mais corrigez-le dans un commit séparé de la refactorisation.

Étapes :
1. `cd groupe1-14-decembre/equipe-2-integration-cloud/refacto && python -m unittest discover -v` : les tests sont verts au départ.
2. Ajoutez un test qui documente un comportement existant non couvert.
3. Demandez un plan en petites étapes. Validez-le avant toute modification.
4. Après chaque étape, relancez les tests.
5. Un commit pour la refactorisation, distinct du correctif de l'incident du matin.

## 14 h 25 · Skill de revue métier

Copiez `.claude/skills/revue-mr/` vers `.claude/skills/revue-integration/` et adaptez la grille : codes retour exploitables par l'ordonnanceur, messages d'erreur avec numéro de ligne, aucun chemin de production en dur.

Puis demandez au sous-agent `relecteur` un second avis sur votre diff, et vérifiez au moins un de ses constats dans le code.

Plugin à regarder : oh-my-claudecode pour comparer une revue à plusieurs agents avec la revue de la skill.

## 15 h 20 · Prototype · Lots d'import en échec dans le journal

**Besoin.** Repérer les lots en échec dans le journal d'import nocturne et afficher le motif, pour que l'astreinte sache quoi relancer à 7 h.

Le contrat est dans `prototype/lots_en_echec.py`. Le test d'acceptation `prototype/test_acceptation.py` est rouge au départ. Il doit passer au vert sans être modifié. Vous pouvez ajouter vos propres tests.

Cas pièges à ne pas rater : WARN contre ERROR, lot interrompu, erreur récupérée, ligne corrompue.

**Bonus.** Faites renvoyer au prototype un code retour non nul quand au moins un lot est en échec, pour qu'un ordonnanceur puisse déclencher une alerte.

## Pipeline GitLab

Les jobs `g1-e2-refacto` et `g1-e2-prototype` se lancent dès que votre branche modifie ce dossier. Préfixe de branche : `g1-e2/`.
