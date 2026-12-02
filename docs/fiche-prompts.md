# Fiche de prompts · Claude Code chez FM Logistic

## La structure COCHE-TM

- **C**ontexte : application, utilisateurs, fichiers concernés.
- **O**bjectif : le résultat métier attendu, en une phrase.
- **C**ontraintes : ce qui ne doit pas changer, langage, dépendances interdites.
- **H**ypothèses : ce que vous croyez vrai et que Claude doit vérifier.
- **E**xemples : une entrée et la sortie attendue.
- **T**ests : la commande qui prouve que c'est fini.
- **M**ode : Plan d'abord, exécution après validation.

## Prompts de la journée

**Explorer**
> Explique-moi le parcours d'un événement transporteur dans ce dépôt, du fichier d'entrée à la sortie. Cite les fichiers et les lignes. Ne modifie rien.

**Diagnostiquer**
> Lance les tests, lis le message d'échec et le code concerné. Donne une hypothèse sur la cause et la commande qui la vérifie. Attends ma validation avant de modifier un fichier.

**Corriger**
> Propose le correctif le plus simple qui respecte les règles du README. Ajoute les tests demandés, lance la même commande que le pipeline et liste les cas couverts. Laisse-moi relire le diff avant le commit.

**Refactoriser**
> Ajoute d'abord un test qui documente le comportement actuel. Propose un plan en petites étapes. Après chaque étape, relance les tests. Les sorties, les messages et les codes retour ne doivent pas changer.

**Relire**
> Utilise la skill revue-mr sur ma branche, puis demande au sous-agent relecteur un second avis. Donne-moi uniquement les constats prouvés par une commande.

## Les modes de permission

| Mode | Quand l'utiliser |
|---|---|
| Manuel (demande à chaque action) | Découverte, dépôt sensible |
| Plan | Toute tâche de plus de deux fichiers : on valide le plan avant d'écrire |
| Auto (accepte les modifications) | Tâche cadrée, tests en place, branche dédiée |
| Bypass | Jamais sur un vrai dépôt. Démonstration sur un dossier jetable uniquement |
