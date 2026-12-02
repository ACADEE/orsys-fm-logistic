# Exercices · Formation « Développer avec Claude Code » · FM Logistic

Formation ORSYS animée par ACADEE. Toutes les données de ce dépôt sont fictives.

## Démarrer

1. Importez ce dépôt dans un projet GitLab privé à votre binôme : voir [docs/importer-dans-gitlab.md](./docs/importer-dans-gitlab.md).
2. Clonez votre projet GitLab, ouvrez-le dans Claude Desktop puis dans VS Code.
3. Vérifiez : `python --version` (3.12 ou plus) puis `cd incident-livraisons-doublons && python -m unittest discover -v`. Un échec est attendu.

## Atelier commun du matin

- [Incident logistique · des livraisons comptées deux fois](./incident-livraisons-doublons/)

## Groupe 1 · Lundi 14 décembre 2026

| Équipe | Dossier | Refactorisation | Prototype |
|---|---|---|---|
| 1 | [Réseau entrepôts](./groupe1-14-decembre/equipe-1-reseau/) | Contrôle de l'inventaire réseau des entrepôts | Équipements réseau hors ligne depuis trop longtemps |
| 2 | [Intégration système et cloud](./groupe1-14-decembre/equipe-2-integration-cloud/) | Script d'import TMS | Lots d'import en échec dans le journal |
| 3 | [Cybersécurité](./groupe1-14-decembre/equipe-3-cybersecurite/) | Synthèse du journal d'authentification du portail WMS | Alertes force brute et compte compromis |
| 4 | [Projet et intégration](./groupe1-14-decembre/equipe-4-projet-integration/) | Script d'import TMS | Colis dont le statut stagne au-delà d'un seuil |

## Groupe 2 · Mardi 15 décembre 2026

| Équipe | Dossier | Refactorisation | Prototype |
|---|---|---|---|
| 1 | [Développement](./groupe2-15-decembre/equipe-1-developpement/) | Script d'import TMS | Colis dont le statut stagne au-delà d'un seuil |
| 2 | [Intégration applicative (trinôme)](./groupe2-15-decembre/equipe-2-integration-applicative/) | Conversion du fichier statuts transporteur vers le format interne | Lots d'import en échec dans le journal |
| 3 | [Intégration et données](./groupe2-15-decembre/equipe-3-integration-donnees/) | Script d'import TMS | Doublons et événements orphelins dans la base de suivi |
| 4 | [Intégration des flux](./groupe2-15-decembre/equipe-4-integration-flux/) | Conversion du fichier statuts transporteur vers le format interne | Rapprochement commandes WMS et expéditions TMS |
| 5 | [Pilotage de l'ingénierie](./groupe2-15-decembre/equipe-5-pilotage/) | Indicateurs hebdomadaires de ponctualité par site | Indicateurs de pilotage des merge requests |

## Outils partagés

- [Skill de revue](./.claude/skills/revue-mr/SKILL.md) à adapter à votre métier
- [Sous-agent relecteur](./.claude/agents/relecteur.md)
- [Connecteur MCP de démonstration](./mcp/serveur_suivi_fm.py), déclaré dans `.mcp.json`, en lecture seule
- [Permissions du projet](./.claude/settings.json)
- [Fiche de prompts](./docs/fiche-prompts.md) et [grille de relecture de MR](./docs/grille-relecture-mr.md)

## Pipeline

Le fichier `.gitlab-ci.yml` à la racine contient un job pour l'incident et deux jobs par équipe (`refacto` et `prototype`). Un job ne se lance que si votre branche modifie son dossier.
