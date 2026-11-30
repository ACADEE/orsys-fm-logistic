# Atelier Claude Code et GitLab CI/CD

## Incident logistique · Des livraisons comptées deux fois

**Durée indicative** 60 minutes · **Prérequis** Git, Python 3.12, Claude Code et accès au projet GitLab d’exercice.

La DSI maintient le flux qui alimente le tableau de bord des expéditions depuis le système de gestion du transport (TMS). Après une interruption, un transporteur renvoie une partie de son lot. Le traitement republie des événements déjà reçus et le tableau de bord compte certaines livraisons deux fois. L’exploitation doit pouvoir rejouer le lot sans fausser les chiffres.

**Mission** Corriger le traitement avec Claude Code, prouver le comportement par des tests et livrer une merge request GitLab avec un pipeline au vert. Le code et les données de cet atelier sont fictifs.

### Le comportement attendu

| Situation | Résultat |
| --- | --- |
| Un même transporteur renvoie le même identifiant d’événement dans un lot | Garder sa première occurrence |
| Deux transporteurs utilisent le même identifiant d’événement | Garder les deux événements |
| Un colis passe de `IN_TRANSIT` à `DELIVERED` avec deux identifiants différents | Garder les deux mises à jour |
| Le lot est vide | Renvoyer une liste vide |

La sortie conserve l’ordre d’arrivée et les données des événements retenus. La déduplication de cet exercice se limite au lot traité par un appel.

## 1. Diagnostiquer l’incident · 15 min

1. Clonez le dépôt depuis le bouton **Code** de GitLab.
2. Créez une branche dédiée. Remplacez `prenom` par votre prénom.
3. Reproduisez le job `tests` du pipeline GitLab. Un échec sur le rejeu est attendu au départ.

```bash
git switch -c exercice/prenom-flux-transporteur
python -m unittest discover -v
claude
```

**Prompt à essayer**

> Analyse le job de test, le message d’échec et le traitement du lot. Explique ce que les résultats prouvent, propose une hypothèse sur la cause et montre comment la vérifier. Attends ma validation avant de modifier les fichiers.

## 2. Corriger et prouver le résultat · 25 min

1. Ajoutez un test où deux transporteurs utilisent le même identifiant d’événement.
2. Complétez les tests avec un rejeu intercalé entre plusieurs événements. Vérifiez l’ordre de sortie et la conservation de la première occurrence.
3. Demandez à Claude Code un correctif ciblé. Vérifiez que les tests publics restent intacts et que les nouveaux tests couvrent le comportement attendu.
4. Relisez le diff en binôme et relancez les tests.

```bash
python -m unittest discover -v
git diff --check
git diff
```

**Prompt à essayer**

> Propose le correctif le plus simple qui respecte les règles métier du README. Ajoute les tests demandés, lance la même commande que le pipeline et explique quels cas ces tests couvrent. Laisse-moi relire le diff avant de préparer le commit.

## 3. Pousser la branche et vérifier la merge request · 20 min

Après relecture, commitez les fichiers modifiés et poussez la branche. Vous pouvez lancer ces commandes vous-même ou demander à Claude Code de les exécuter après avoir validé le diff.

```bash
git add transport_events.py test_transport_events.py
git commit -m "Dédupliquer les événements transporteur rejoués"
git push -u origin HEAD
```

Ouvrez une **merge request en brouillon** vers la branche par défaut depuis GitLab. Si vous utilisez déjà la CLI GitLab, la commande `glab mr create --draft --fill` est également possible après authentification.

Dans la description de la MR, indiquez la cause de l’incident, la règle de déduplication, les cas testés et le lien vers le pipeline. Vérifiez que le job `tests` réussit sur le dernier commit de la MR. Présentez le diff à un binôme avant toute fusion.

### Critères de réussite

- L’échec initial est reproduit et sa cause est expliquée.
- Les doublons disparaissent, les événements légitimes restent présents et l’ordre est conservé.
- Les nouveaux tests vérifient les cas limites demandés.
- Le dernier pipeline de la merge request est au vert et un binôme a relu le diff.

### Pour le débrief

Le lot peut également être rejoué dans une autre exécution du traitement. Où stockeriez-vous la preuve qu’un événement a déjà été traité pour résister à un redémarrage ou à deux traitements simultanés ? Expliquez le compromis et proposez un test d’intégration.
