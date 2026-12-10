# Documentation et ressources de test

Ce dossier regroupe les consignes du module, des supports de cours et des exemples Python. Il ne contient pas le code de l’application web .NET à tester. Le projet Selenium `my_web_test_project` cible le site de démonstration SauceDemo et sert de référence pédagogique Page Object Model, pas de test de l’application e-sport.

La suite active du frontend et les tests .NET de l’application sont à la racine du dépôt de test : consultez [`../README.md`](../README.md). Sa suite Selenium reprend la structure de `my_web_test_project` (`Configurations`, `pages`, `tests`, `utilities`).

## Consignes du projet

Le document de référence est [`GUIDELINE DU PROJET.docx`](GUIDELINE%20DU%20PROJET.docx). Il demande notamment :

- des tests statiques et dynamiques, avec des preuves des revues ou analyses réalisées ;
- des tests unitaires, d’intégration et système ;
- des cas fonctionnels et au moins un test automatisé ;
- au moins un type de test non fonctionnel, avec justification ;
- la documentation des techniques de test et la traçabilité exigences → scénarios → cas de test → résultats ;
- un rapport final, des résultats d’exécution et la déclaration de toute utilisation d’IA.

## Contenu

| Chemin | Description |
|---|---|
| `AUTOMATISATION DU TRAITEMENT DES COMMANDE CLIENT PRESENTATION.pptx` | Présentation d’un projet d’automatisation du traitement de commandes clients par e-mail. |
| `Selenium.pdf` | Support de référence sur Selenium. |
| `Série Test automatique.pdf` | Série de ressources sur les tests automatisés. |
| `Test 1 with selenium.pdf` | Support d’exercice Selenium. |
| `scrap my tek2324.pdf` | Document PDF conservé dans les ressources ; son nom ne précise pas son contenu. |
| `UnitTest/` | Exercices pytest sur la recherche du minimum d’une liste et le calcul d’une mention. |
| `my_web_test_project/` | Exemple Selenium/Pytest avec Page Object, données Excel, configuration, journalisation et captures d’écran. |

## Exécution des exemples

### Tests unitaires

Depuis `docs/UnitTest`, installer pytest et le greffon requis par `pytest.ini` (`-n auto`), puis lancer :

```powershell
python -m pip install pytest pytest-xdist
python -m pytest
```

Sans `pytest-xdist`, lancer ponctuellement les tests sans l’option configurée :

```powershell
python -m pytest -o addopts= -q
```

### Exemple Selenium

Depuis `docs/my_web_test_project`, installer `pytest`, `selenium` et `openpyxl`, disposer de Google Chrome et lancer :

```powershell
python -m pytest
```

Les tests ouvrent SauceDemo et nécessitent un accès réseau ainsi qu’un navigateur compatible. `test_004.py` lit `TestData/LoginData.xlsx` avec `openpyxl`. Le dépôt ne fournit pas de fichier de dépendances : les versions des paquets ne sont donc pas verrouillées.

## Résultat de la vérification

- Les 6 tests de `UnitTest` passent avec `python -m pytest -o addopts= -q`.
- La collecte des tests Selenium a trouvé 11 tests, mais a échoué sur `test_004.py` dans l’environnement vérifié, car `openpyxl` n’y est pas installé. Les tests navigateur n’ont pas été exécutés.
- Les quatre PDF ont un en-tête PDF et un marqueur de fin de fichier ; leur contenu détaillé n’a pas pu être vérifié, car aucun extracteur PDF n’est disponible dans l’environnement.
- La fixture Selenium `setup` crée un navigateur sans mécanisme de finalisation (`yield`/teardown). Un échec de test peut donc laisser le navigateur ouvert ; plusieurs tests gèrent aussi leur navigateur différemment.
- Les exemples actuels ne démontrent pas à eux seuls l’ensemble des exigences du document de référence : les tests unitaires portent sur des fonctions Python d’exercice, tandis que les tests système ciblent SauceDemo. Aucun test d’intégration de l’application .NET, dossier de tests statiques, cas non fonctionnel, tableau de traçabilité ou rapport final n’est identifié dans ce dossier.
- Les répertoires `.pytest_cache` et `__pycache__`, les fichiers `.pyc`, le journal et les captures présents sont des artefacts générés ou de démonstration ; ils ne remplacent pas les livrables et preuves demandés par les consignes.
