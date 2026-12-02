# Importer les exercices dans votre GitLab

Le dépôt de référence est public sur GitHub : https://github.com/ACADEE/orsys-fm-logistic
Chaque binôme le copie dans un projet GitLab à lui, puis travaille et ouvre ses merge requests là-bas.

## Option A · Import depuis l'interface GitLab (recommandé)

1. GitLab, **New project**, puis **Import project**, puis **Repository by URL**.
2. URL : `https://github.com/ACADEE/orsys-fm-logistic.git`
3. Nom du projet : `claude-code-<prenom1>-<prenom2>`. Visibilité : **Private**.
4. Ajoutez votre binôme comme membre **Developer**.

## Option B · En ligne de commande

```bash
git clone https://github.com/ACADEE/orsys-fm-logistic.git
cd orsys-fm-logistic
git remote rename origin github
git remote add origin <URL de votre projet GitLab vide>
git push -u origin main
```

## Vérifier le pipeline

1. **Build**, puis **Pipelines**, puis **Run pipeline** sur `main`.
2. Le job `incident-livraisons` échoue. C'est voulu : c'est l'incident du matin.
3. Les jobs de votre équipe se déclenchent dès qu'une branche modifie votre dossier.

Si aucun runner ne prend le job, demandez à votre administrateur GitLab quel runner utiliser. Sur gitlab.com, les runners partagés peuvent demander une vérification du compte.
