# Dépôt d'exercices · Formation Claude Code FM Logistic (ORSYS)

Toutes les données de ce dépôt sont fictives. Les transporteurs, sites, colis et adresses IP sont inventés.

## Règles pour Claude

- Lis le README du dossier de l'équipe et ses tests avant de proposer un changement.
- Travaille uniquement dans le dossier de l'équipe indiqué dans la demande, et dans `incident-livraisons-doublons/` pour l'atelier du matin.
- Lance les tests avec `python -m unittest discover -v` depuis le dossier concerné. C'est la commande du pipeline GitLab.
- Ne supprime ni n'affaiblis jamais une assertion existante. Si un test te semble faux, explique pourquoi et attends la décision.
- Garde chaque correctif ciblé. Une refactorisation et un correctif métier vont dans deux commits séparés.
- Python 3.12, bibliothèque standard uniquement. Pas de dépendance à installer.
- Attends la validation du binôme avant tout commit ou push.
- N'introduis jamais de donnée réelle, de secret ou d'adresse de production.

## Organisation

- `incident-livraisons-doublons/` : atelier commun du matin.
- `groupe1-14-decembre/` et `groupe2-15-decembre/` : un dossier par équipe, avec `refacto/` et `prototype/`.
- `.claude/skills/revue-mr/` : skill de revue à adapter à ton métier.
- `.claude/agents/relecteur.md` : sous-agent de seconde lecture.
- `mcp/` et `.mcp.json` : connecteur MCP de démonstration, en lecture seule.
- `docs/` : fiche de prompts, grille de relecture, import dans GitLab.
