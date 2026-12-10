# Projet de test — Tournois E-Sports

Ce projet teste l'API ASP.NET Core et l'application Angular réelles situées dans les dépôts voisins `TournoisE-Sports` (back) et `TournoisE-Sports-Front` (front). Il suit le document [`docs/GUIDELINE DU PROJET.docx`](docs/GUIDELINE%20DU%20PROJET.docx) et reprend les commandes et contrats décrits dans les README du backend et du frontend.

Les anciens exemples `docs/UnitTest` et `docs/my_web_test_project` restent des supports pédagogiques. Le second cible SauceDemo et n'est pas utilisé par cette suite.

## Contenu

| Chemin | Couverture |
|---|---|
| `tests/backend/TournoisE-Sports.Tests/RankingServiceTests.cs` | Tests unitaires du classement (points, différence, ordre, scores manquants). |
| `tests/backend/TournoisE-Sports.Tests/ApiIntegrationTests.cs` | Authentification JWT, autorisations, pagination et création/liste de jeux via HTTP. |
| `tests/backend/TournoisE-Sports.Tests/TestApplicationFactory.cs` | Hôte API de test isolé avec SQLite en mémoire et seed de test. |
| `Configurations/config.ini`, `pages/`, `utilities/` | Configuration, Page Objects Selenium, lecture de propriétés et journalisation. Cette structure reprend `docs/my_web_test_project`. |
| `tests/conftest.py`, `tests/test_*.py` | Fixture navigateur partagée et tests Selenium système des formulaires de connexion/inscription, de la navigation, du guard de route et du parcours connecté. |
| `TestData/` et `Logs/` | Documentation des données requises et journal d'exécution local. Aucun mot de passe n'est enregistré dans les fichiers. |
| `pytest.ini`, `requirements.txt` | Configuration et dépendances Python des tests système. |
| `docs/test-cases.md` | Cas de test documentés : niveau, technique, préconditions, résultat attendu et exécution. |
| `docs/traceability.md` | Correspondance entre exigences, scénarios, tests et résultats. |
| `docs/static-review.md` | Activités statiques et constats vérifiés dans les sources. |
| `docs/execution-report.md` | Résultats réellement observés et limites restantes. |

## Prérequis

- .NET SDK 9, accès au dépôt backend et restauration NuGet.
- Node.js/npm compatibles avec Angular 17 et les dépendances déjà déclarées dans le dépôt frontend.
- Python 3.10+ avec pip.
- Microsoft Edge (configuration par défaut) ou Firefox, avec son navigateur et son WebDriver pour Selenium.
- Pour le parcours système connecté : API et frontend lancés, base de test/développement migrée et seedée. La base du test API xUnit est distincte : SQLite en mémoire.

## Exécution

### Tests unitaires et d'intégration API

Depuis `TournoisE-sports-TEST` :

```powershell
dotnet test .\TournoisE-Sports-Test.sln
```

Le projet de test crée une base SQLite en mémoire par test, remplace le fournisseur SQL Server pour cet hôte seulement, puis laisse le seed de l'API créer son administrateur et ses données d'exemple. Aucun accès à votre base SQL Server de développement n'est requis.

Pour générer un rapport exploitable :

```powershell
dotnet test .\TournoisE-Sports-Test.sln --logger "trx;LogFileName=backend-tests.trx" --results-directory .\artifacts\reports
```

### Tests système du frontend

Dans un premier terminal, lancer l'API avec la configuration et la base décrites dans `TournoisE-Sports/TournoisE-Sports/README_Back_end.md`. Dans un deuxième terminal, lancer Angular :

```powershell
Set-Location 'D:\IIT\DOTNET\TournoisE-Sports-Front'
npm start
```

Le frontend est disponible sur `http://localhost:4200`. Vérifier que `src/environments/environment.development.ts` pointe vers l'URL de l'API réellement démarrée. Le dépôt frontend utilise actuellement `https://localhost:7001/api`; respecter aussi la configuration CORS documentée par l'API.

Installer les dépendances une fois, depuis la racine du projet de test :

```powershell
Set-Location 'D:\IIT\DOTNET\TournoisE-sports-TEST'
python -m pip install -r .\requirements.txt
```

Dans le terminal Python, définir les identifiants locaux puis lancer la suite :

```powershell
$env:ESPORT_FRONTEND_URL = 'http://localhost:4200'
$env:ESPORT_E2E_ADMIN_EMAIL = '<email du compte admin seedé>'
$env:ESPORT_E2E_ADMIN_PASSWORD = '<mot de passe du compte admin seedé>'
python -m pytest -v
```

Les valeurs du compte sont fournies par votre configuration locale de seed ; elles ne sont pas stockées dans le dépôt de test. Sans variables d'identifiants, les tests de formulaire et de guard s'exécutent et le parcours connecté est marqué *skipped*. Les tests Selenium ne lancent ni l'API ni Angular.

La suite navigateur suit le pattern Page Object Model : les sélecteurs et actions de page sont dans `pages/`, les options dans `Configurations/config.ini`, le chargement de configuration et les logs dans `utilities/`, et les scénarios dans `tests/`.

### Build frontend

Le build Angular reste le contrôle de compilation du frontend :

```powershell
Set-Location 'D:\IIT\DOTNET\TournoisE-Sports-Front'
npm run build
```

## Résultats et statut

Les attentes et critères de réussite sont dans `docs/test-cases.md`. Un résultat n'est considéré comme exécuté qu'après lancement de la commande correspondante. Les rapports TRX et les artefacts navigateur sont générés localement et exclus du contrôle de version.

À la dernière exécution, les 7 tests xUnit et les 8 tests système Edge réussissent avec l'API, le frontend et les identifiants admin disponibles. Voir le [`rapport d'exécution`](docs/execution-report.md). Le build Angular réussit avec deux avertissements `NG8107` dans `tournoi-matchs.component.ts`; le build backend réussit avec un avertissement `CS0108` dans `Esport.Application/Interfaces/IRepositories.cs`. Ces avertissements sont consignés comme constats statiques.

## Techniques et limites

- Tests unitaires : classement alimenté par des doubles de repositories (boîte blanche).
- Tests d'intégration : HTTP réel via `WebApplicationFactory`, Identity, JWT, MediatR et EF Core SQLite (boîte noire et valeurs nominales/limites).
- Tests système : parcours navigateur Edge, validation de formulaire, redirection d'accès et consultation de données (boîte noire).
- Contrôle non fonctionnel : présence des libellés associés aux champs et prévention d'envoi d'un formulaire vide ; ce contrôle ciblé ne remplace pas un audit complet WCAG.
- La base SQLite vérifie les interactions API/EF Core, mais n'est pas SQL Server ; les comportements spécifiques au fournisseur SQL Server restent à tester séparément.

## Conformité au guideline et utilisation de l'IA

Les trois niveaux obligatoires sont couverts : tests unitaires et d'intégration du backend avec xUnit/.NET, tests système du frontend avec pytest/Selenium. Le guideline recommande pytest et Selenium, sans imposer un langage unique ; xUnit teste directement les services et l'API .NET. Les cas, techniques, résultats et correspondances aux exigences sont documentés dans `docs/test-cases.md` et `docs/traceability.md`.

GitHub Copilot (IA) a été utilisé pour aider à générer et organiser des scénarios, scripts de test et documents de test. Les résultats ont été vérifiés par exécution des tests et builds indiqués dans `docs/execution-report.md` ; l'utilisation de l'IA ne remplace pas une revue humaine. Une preuve de revue par un autre membre du groupe reste à compléter si elle est exigée pour la remise.

Voir le plan et les livrables dans le dossier [`docs/`](docs/).
