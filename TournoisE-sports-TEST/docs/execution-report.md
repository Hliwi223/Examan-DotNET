# Rapport d'exécution

**Date :** 6 décembre 2026  
**Système sous test :** API ASP.NET Core .NET 9 et frontend Angular 17  
**Environnement :** Windows, .NET SDK 9.0.318, Node/npm du dépôt frontend, Python 3.12, Microsoft Edge headless

## Déclaration d'utilisation de l'IA

GitHub Copilot a aidé à générer et organiser les scénarios, scripts automatisés et documents de test. Les tests et builds listés ci-dessous ont été exécutés pour vérifier les résultats rapportés. La revue statique assistée par IA n'est pas une revue indépendante par un autre membre du groupe ; cette preuve humaine reste à compléter avant la remise si elle est requise.

## Résultats

| Vérification | Résultat | Détail |
|---|---|---|
| Tests unitaires + intégration API | Réussi | 7 réussis, 0 échec, 0 ignoré. Base SQLite en mémoire isolée; aucune base de développement modifiée. |
| Tests système navigateur Page Object Model | Réussi | 8 réussis, 0 échec, 0 ignoré, après configuration des identifiants admin locaux. Page Objects LoginPage/RegisterPage/TournoisPage; formulaires, navigation, redirection anonyme et parcours connecté vérifiés. |
| Parcours connecté navigateur (ST-003) | Réussi | Connexion admin et affichage de `Spring Cup 2026` vérifiés dans Edge; API et Angular actifs. |
| Build frontend | Réussi avec avertissements | `npm run build`; 2 avertissements `NG8107` dans `tournoi-matchs.component.ts`. |
| Build backend | Réussi avec avertissement | `dotnet build TournoisE-Sports.sln --no-restore --verbosity quiet`; 1 avertissement `CS0108` dans `IRepositories.cs`. |

## Artefacts

- Résultats xUnit au format TRX : `artifacts/reports/backend-tests.trx` (généré localement, exclu du contrôle de version).
- Résultats Selenium au format JUnit XML : `artifacts/reports/validation-selenium.xml` (généré localement, exclu du contrôle de version).
- Dernière exécution ciblée ST-003 : `python -m pytest -v tests\test_admin_tournament_flow.py` — 1 réussi.
- Cas et états individuels : [`test-cases.md`](test-cases.md).
- Correspondance exigences/résultats : [`traceability.md`](traceability.md).
- Constats statiques : [`static-review.md`](static-review.md).

## Conclusion

Les tests unitaires et d'intégration couvrent les calculs du classement, la connexion JWT, la réponse 401 sans jeton, les rôles, la création d'un jeu et la pagination. Les tests navigateur organisés selon le Page Object Model du projet de référence confirment les contrôles d'accès Angular, les règles de validation des formulaires de connexion et d'inscription, la navigation interne et le parcours connecté frontend → API. Le test de confirmation de mot de passe a également permis de corriger un message d'erreur qui n'était pas affiché lorsque les valeurs différaient. Le test d'authentification vérifie une donnée située après la première carte; son attente Selenium a été corrigée pour parcourir tous les titres de tournois affichés.

SQLite est utilisé pour isoler les tests d'intégration; aucune conclusion n'est tirée sur les différences spécifiques à SQL Server. Le contrôle accessibilité est limité aux libellés et au bouton de soumission, sans prétention de conformité WCAG complète.
