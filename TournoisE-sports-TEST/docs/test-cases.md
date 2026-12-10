# Plan et cas de test

## Stratégie

Le système sous test est constitué de l'API .NET 9 et de son frontend Angular 17. Les tests sont séparés selon les niveaux obligatoires du guideline : unitaires (règles de classement), intégration (contrôleurs, authentification, autorisation, MediatR et persistance EF Core), puis système (parcours navigateur). Les scénarios utilisent les données seedées ou des données uniques par exécution.

La base des tests API est un SQLite en mémoire isolé, créé par `WebApplicationFactory`; elle ne touche pas à la base SQL Server locale. Les tests Selenium nécessitent au contraire les deux applications en fonctionnement, une base seedée et Edge.

## Cas

| ID | Niveau / type | Technique et motivation | Prérequis / données | Étapes | Résultat attendu | Résultat observé |
|---|---|---|---|---|---|---|
| UT-001 | Unitaire, fonctionnel | Boîte blanche; vérifier le calcul interne des points et départages. | Classement avec Alpha, Bravo et Charlie; chaque équipe a une victoire, une défaite et une différence de points distincte. | Appeler `GetClassementAsync(7)` puis vérifier rangs, victoires, défaites, matchs et différence. | 3 points par victoire; ordre selon différence; statistiques et rang cohérents. | Réussi — `dotnet test`, 6 décembre 2026 |
| UT-002 | Unitaire, fonctionnel | Boîte blanche; tester le cas limite des scores absents. | Deux équipes inscrites; un match terminé avec `ScoreEquipeA` et `ScoreEquipeB` absents. | Appeler `GetClassementAsync(7)` puis comparer l'ordre et les statistiques. | Match ignoré dans les statistiques; égalité départagée par nom. | Réussi — `dotnet test`, 6 décembre 2026 |
| IT-001 | Intégration, sécurité fonctionnelle | Boîte noire; vérifier la frontière HTTP d'une requête anonyme. | Hôte API de test et SQLite en mémoire; aucun jeton. | Envoyer `GET /api/jeux`. | HTTP 401. | Réussi — `dotnet test`, 6 décembre 2026 |
| IT-002 | Intégration, fonctionnel | Boîte noire; vérifier le contrat nominal d'authentification JWT. | Administrateur déterministe créé par le seed de test. | Envoyer `POST /api/auth/login` avec les identifiants de test; décoder et valider le JWT. | HTTP 200, jeton signé valide, rôle Admin, e-mail correct et expiration future. | Réussi — `dotnet test`, 6 décembre 2026 |
| IT-003 | Intégration, fonctionnel | Boîte noire; vérifier la création persistée puis la lecture paginée. | Administrateur authentifié; nom de jeu unique généré par test. | Envoyer `POST /api/jeux`, puis `GET /api/jeux?page=1&pageSize=10`. | HTTP 201 puis 200; élément créé présent dans `items`; page et taille valides. | Réussi — `dotnet test`, 6 décembre 2026 |
| IT-004 | Intégration, sécurité fonctionnelle | Boîte noire; tester deux classes de rôle (Joueur/Admin). | Nouveau joueur et mot de passe synthétiques uniques au test; rôle attribué par inscription. | Inscrire le joueur, se connecter, lire `GET /api/jeux`, puis poster un jeu. | Lecture autorisée (200); création réservée refusée (403). | Réussi — `dotnet test`, 6 décembre 2026 |
| IT-005 | Intégration, sécurité fonctionnelle | Boîte noire; valeur invalide pour le mot de passe. | E-mail de l'admin seedé et mot de passe incorrect. | Envoyer `POST /api/auth/login`. | HTTP 401; aucun JWT délivré. | Réussi — `dotnet test`, 6 décembre 2026 |
| ST-001 | Système, ergonomie/accessibilité ciblée | Boîte noire; Page Object `LoginPage`; vérifier des noms accessibles et prévenir la soumission vide. | Frontend lancé; Edge sans session. | Ouvrir `/login`, inspecter types de champs/libellés, vérifier l'état du bouton. | Champs e-mail/mot de passe et labels associés; bouton désactivé tant que vide. | Réussi — `python -m pytest -v`, 6 décembre 2026 |
| ST-002 | Système, fonctionnel | Boîte noire; Page Objects `TournoisPage` et `LoginPage`; vérifier le guard depuis un parcours non authentifié. | Frontend lancé; profil Edge neuf sans session locale. | Ouvrir `/tournois`. | Redirection vers `/login` et formulaire de connexion visible. | Réussi — `python -m pytest -v`, 6 décembre 2026 |
| ST-003 | Système, fonctionnel | Boîte noire; Page Objects `LoginPage` et `TournoisPage`; valider un parcours utilisateur complet plutôt qu'un appel isolé. | API et Angular lancés; base seedée; CORS/certificat configurés; identifiants Admin fournis par variables d'environnement. | Se connecter dans Edge puis attendre l'affichage du tournoi seedé `Spring Cup 2026`. | Connexion réussie; liste et tournoi seedé visibles dans l'interface. | Réussi — 6 décembre 2026 |
| ST-004 | Système, fonctionnel | Boîte noire; Page Object `LoginPage`; classes d'équivalence e-mail invalide/valide. | Frontend lancé; Edge sans session; aucune API requise. | Saisir une adresse mal formée puis saisir une adresse valide avec un mot de passe. | Le bouton reste désactivé pour l'adresse mal formée et s'active avec les deux champs valides; aucune requête de connexion envoyée. | Réussi — 6 décembre 2026 |
| ST-005 | Système, fonctionnel et ergonomie/accessibilité ciblée | Boîte noire; Page Object `RegisterPage`; vérifier les libellés, champs obligatoires et confirmation du mot de passe. | Frontend lancé; Edge; aucune API requise. | Ouvrir `/register`, vérifier les libellés, saisir des mots de passe différents. | Les champs sont libellés; le formulaire vide et le formulaire avec mots de passe différents ne peuvent pas être soumis; le message d'écart est visible. | Réussi — 6 décembre 2026 |
| ST-006 | Système, fonctionnel | Boîte noire; Page Objects `RegisterPage` et `LoginPage`; vérifier la navigation interne. | Frontend lancé; Edge; aucune API requise. | Ouvrir `/register`, cliquer sur « Se connecter ». | La page `/login` et son formulaire s'affichent. | Réussi — 6 décembre 2026 |

## Critères d'entrée

- Restaurer et compiler le projet de test .NET 9.
- Pour ST-001/ST-002, installer `requirements.txt`, le frontend est lancé et Edge/WebDriver est disponible.
- Pour ST-003, l'API accepte les requêtes depuis l'origine Angular, la base est migrée/seedée et les deux variables d'identifiants Selenium sont définies.

## Critères de sortie

- Aucun test unitaire ou d'intégration en échec.
- Chaque test système est déclaré réussi ou bloqué avec sa cause; les tests ignorés faute de configuration ne sont pas comptés comme réussite.
- Les constats statiques et limites de fournisseur sont conservés dans le rapport.
