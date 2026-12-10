# Revue et contrôles statiques

## Activités réalisées

1. **Compilation du backend** avec `dotnet build TournoisE-Sports.sln --no-restore --verbosity quiet` dans le dépôt backend : réussite, 0 erreur; avertissement `CS0108` dans `Esport.Application/Interfaces/IRepositories.cs:36` (`IMatchRepository.GetByIdAsync` masque le membre hérité de `IRepository<Match>`).
2. **Compilation du frontend** avec `npm run build` dans le dépôt Angular : réussite; deux avertissements `NG8107` dans `src/app/features/tournois/tournoi-matchs.component.ts` aux usages de `editScores[m.id]?.scoreA` et `?.scoreB`, dont le type déclaré n'inclut pas `null`/`undefined`.
3. **Revue statique des consignes et contrats** dans les README du frontend/backend et les routes, services, contrôleurs et modèles concernés. Les points factuels ci-dessous ont été vérifiés contre les sources.

## Preuve et portée de la revue

Cette revue documente les fichiers et constats techniques examinés ci-dessous. Elle constitue une revue statique assistée par IA, pas une revue entre membres du groupe : aucun nom de réviseur humain ni validation indépendante n'a été fourni. Pour satisfaire l'exigence de preuve de revue entre membres, un membre du groupe doit compléter la revue et consigner son nom, la date, les fichiers examinés et ses remarques avant la remise.

GitHub Copilot (IA) a contribué à la génération et à l'organisation des cas de test, scripts et documents. Les résultats ont été confrontés aux sources et vérifiés par les commandes d'exécution consignées dans `execution-report.md`.

## Constats

| ID | Constat | Preuve / source | Impact et suivi |
|---|---|---|---|
| SR-01 | Le build .NET a un avertissement de membre masqué. | `Esport.Application/Interfaces/IRepositories.cs:36` | Aucun échec de compilation observé; revoir l'interface ou déclarer explicitement l'intention. |
| SR-02 | Le build Angular a deux chaînes optionnelles redondantes. | `TournoisE-Sports-Front/src/app/features/tournois/tournoi-matchs.component.ts` | Avertissements de compilation uniquement; vérifier le typage de `editScores`. |
| SR-03 | L'URL d'API configurée par le frontend est `https://localhost:7001/api`; les instructions de lancement doivent utiliser la même adresse et CORS doit autoriser `http://localhost:4200`. | `src/environments/environment.development.ts`; `TournoisE-Sports/TournoisE-Sports/Program.cs` | Une divergence de port/certificat/CORS bloque les tests système; vérifier avant ST-003. |
| SR-04 | Le contrôle navigateur utilise les rôles/écrans de la vraie application; les exemples SauceDemo ne couvrent pas le système sous test. | `src/app/app.routes.ts`; `docs/my_web_test_project/tests/` | Les anciens exemples sont conservés comme supports, hors de la nouvelle suite. |

## Limites

Cette revue et les builds constituent des activités statiques, mais pas un audit de sécurité ni une analyse exhaustive de couverture. Les tests EF Core utilisent SQLite en mémoire; ils ne démontrent pas les comportements propres à SQL Server. Le contrôle ergonomie/accessibilité se limite aux libellés et à la validation de soumission, sans audit WCAG automatisé.
