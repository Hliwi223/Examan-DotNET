# Traçabilité exigences → scénarios → cas de test → résultats

Les exigences sont issues de `GUIDELINE DU PROJET.docx` et des comportements documentés dans `README_Front_end.md` et `README_Back_end.md`. Les cas et résultats sont détaillés dans [`test-cases.md`](test-cases.md).

| ID exigence | Exigence / source | Scénario | Cas de test | Résultat actuel |
|---|---|---|---|---|
| REQ-01 | Tests unitaires, guideline §4.5 | Calculer le classement d'un tournoi selon points, scores et critères d'égalité. | UT-001, UT-002 | Réussi (2/2) |
| REQ-02 | Authentification JWT, backend README §7; frontend README §6 | Se connecter avec identifiants valides et invalide; valider les entrées de connexion et d'inscription côté interface. | IT-002, IT-005, ST-003–ST-006 | IT-002, IT-005 et ST-003–ST-006 réussis |
| REQ-03 | Authentification requise, backend README §10 | Refuser l'accès API sans jeton; autoriser la lecture d'un joueur connecté. | IT-001, IT-004 | Réussi |
| REQ-04 | Rôles Admin/Organisateur, backend README §10 | Empêcher le rôle Joueur d'effectuer une création réservée aux organisateurs. | IT-004 | Réussi |
| REQ-05 | Liste paginée et CRUD, backend README §11–12 | Créer un jeu et le retrouver dans une réponse paginée. | IT-003 | Réussi |
| REQ-06 | Tests d'intégration obligatoires, guideline §4.5 | Traverser HTTP, contrôleur, Identity/MediatR et EF Core. | IT-001–IT-005 | Réussi (5/5) |
| REQ-07 | Tests système obligatoires, guideline §4.5 | Naviguer dans l'interface et vérifier les gardes et données visibles. | ST-001–ST-003 | Partiel : ST-001 et ST-002 réussis; ST-003 bloqué |
| REQ-08 | Test non fonctionnel au choix, guideline §4.3 | Vérifier les libellés du formulaire et l'état du bouton de soumission. | ST-001, ST-005 | ST-001 et ST-005 réussis; vérification ciblée, pas un audit WCAG |
| REQ-09 | Analyse statique et revue, guideline §4.1 | Compiler puis examiner statiquement les sources et documenter les écarts. | Revue statique dans `static-review.md`; builds des projets source | Builds exécutés; revue documentée |
| REQ-10 | Rapport, traçabilité et preuves, guideline §6 | Conserver les cas, la matrice, les sorties de tests et limites. | Ce document, `test-cases.md`, README et rapports TRX générés | Rapport d'exécution dans `execution-report.md`; TRX local généré |

## Enregistrement des résultats

Après une exécution réelle, remplacer `À exécuter` par `Réussi`, `Échec` ou `Bloqué`, préciser la date et joindre le rapport TRX ou le journal pytest correspondant. Ne pas traiter un test ignoré comme réussi. Les rapports locaux sont exclus du contrôle de version par `.gitignore`.
