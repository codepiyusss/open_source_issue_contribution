# Guide de contribution

Merci de contribuer ! Ce guide vous accompagne dans la création de votre première pull request.

## 1. Trouver une issue

Pour savoir comment examiner les pull requests, veuillez consulter notre [Guide de revue](docs/REVIEWING.md).

- Parcourez les [issues ouvertes](../../issues) et filtrez par `good first issue`.
- Consultez le [Guide des labels](docs/LABELS.md) pour comprendre les labels du dépôt.
- Vous débutez avec les termes de GitHub ? Consultez le [Glossaire](docs/GLOSSARY.md).
- Commentez l'issue pour la prendre en charge. Attendez qu'un mainteneur vous l'attribue.
- Une seule personne par issue. En l'absence d'activité pendant 5 jours, l'issue peut être réattribuée.
- Vous ne savez pas quelle issue choisir ? Consultez [Comment choisir une issue](docs/CHOOSING_AN_ISSUE.md).

## 2. Configurer l'environnement local

```bash
git clone https://github.com/<your-username>/issue.git
cd issue
python -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

Tous les tests doivent réussir (les bugs connus apparaissent comme `xfail`).

Vous débutez avec Git ? Consultez la [Fiche mémo Git](docs/GIT_CHEATSHEET.md) pour une référence rapide des commandes. Vous n'avez jamais écrit de test ? Commencez par [Tester avec pytest](docs/TESTING.md). Vous découvrez des termes GitHub comme fork ou pull request ? Consultez le [Glossaire](docs/GLOSSARY.md).

## Hooks pre-commit

Installez pre-commit :

```bash
pip install pre-commit
```

Installez les hooks Git :

```bash
pre-commit install
```

Exécutez les hooks sur tous les fichiers :

```bash
pre-commit run --all-files
```

## 3. Effectuer votre modification

```bash
git checkout -b fix-short-description
```

- Corrigez le bug ou développez la fonctionnalité.
- **Supprimez le marqueur `@pytest.mark.xfail` du test qui couvre votre issue.**
- Ajoutez des tests pour les nouvelles fonctionnalités.
- Gardez vos modifications petites et ciblées sur une seule issue.

## 4. Vérifier votre travail

```bash
pytest
```

## 5. Valider et pousser vos modifications

Utilisez un message de commit explicite :

```bash
git commit -m "Fix: ignore extra spaces in count_words (closes #3)"
git push origin fix-short-description
```

## 6. Ouvrir une Pull Request

Remplissez le modèle de PR et écrivez `Closes #<issue-number>`. Un mainteneur examinera votre PR, généralement dans les quelques jours qui suivent.

## Foire aux questions

### Comment maintenir mon fork à jour ?

Assurez-vous d'abord que votre répertoire de travail est propre. Validez ou mettez de côté toutes les modifications non validées avant de changer de branche.

Si vous n'avez pas encore ajouté le dépôt original comme remote, ajoutez-le une seule fois :

```bash
git remote add upstream https://github.com/codepiyusss/open_source_issue_contribution.git
```

Récupérez les dernières modifications du dépôt original et fusionnez-les dans votre branche locale `main` :

```bash
git fetch upstream
git switch main
git merge upstream/main
git push origin main
```

Cela met à jour la branche `main` de votre fork avec les dernières modifications du dépôt original.

### Comment résoudre un conflit de fusion ?

Les conflits de fusion surviennent lorsque Git ne peut pas combiner automatiquement les modifications.

1. Exécutez `git status` pour identifier les fichiers en conflit.
2. Ouvrez chaque fichier concerné et recherchez les marqueurs de conflit (`<<<<<<<`, `=======`, `>>>>>>>`).
3. Modifiez les fichiers pour conserver les changements corrects et supprimez les marqueurs de conflit.
4. Ajoutez les fichiers résolus à l'index :

```bash
git add <file-name>
```

5. Terminez la fusion :

```bash
git merge --continue
```

Si vous souhaitez annuler la fusion, exécutez plutôt `git merge --abort`.

### Que faire si la CI échoue ?

1. Ouvrez votre pull request sur GitHub.
2. Vérifiez les contrôles de statut qui ont échoué et consultez les journaux correspondants.
3. Identifiez la cause de l'échec.
4. Reproduisez le problème localement si possible et corrigez-le.
5. Exécutez les tests pertinents avant de pousser vos modifications.

Après avoir corrigé le problème, ajoutez, validez et poussez vos modifications :

```bash
pytest
git add <file-name>
git commit -m "Fix failing CI checks"
git push origin <your-branch-name>
```

Si l'échec n'est pas lié à vos modifications, consultez les journaux et demandez conseil à un mainteneur.

Un contrôle rouge lors d'une première tentative est normal — consultez [Quand la CI échoue](docs/WHEN_CI_FAILS.md) pour apprendre à lire les journaux d'échec et à reproduire le problème.

### Comment ajouter des modifications à une pull request déjà ouverte ?

Vous n'avez pas besoin d'ouvrir une nouvelle pull request.

1. Basculez vers la branche associée à votre pull request existante :

```bash
git switch <your-branch-name>
```

2. Effectuez vos modifications supplémentaires.
3. Ajoutez et validez vos modifications :

```bash
git add <file-name>
git commit -m "Update contribution"
```

4. Poussez vers la même branche :

```bash
git push origin <your-branch-name>
```

GitHub mettra automatiquement à jour votre pull request existante avec les nouveaux commits.

## Style

- Python 3.8+, respectez PEP 8.
- Ajoutez des docstrings aux nouvelles fonctions.
- Ne reformatez pas le code qui n'est pas lié à votre issue.

## Contributions interdites

- Les PR contenant uniquement des modifications d'espaces blancs ou des PR vides.
- La modification de nombreux fichiers sans rapport avec le sujet.
- Les PR générées en masse par l'IA sans compréhension des modifications.

Des questions ? Posez-les dans le fil de discussion de l'issue. Aucune question n'est trop simple. 💚
