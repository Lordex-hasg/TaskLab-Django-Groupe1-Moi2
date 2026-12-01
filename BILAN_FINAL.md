# Bilan final — TaskLab Groupe 1

**Projet :** application web de gestion de tâches réalisée avec Django 5.2 dans le cadre du TP fil rouge de Génie Logiciel (TWIN2, ESATIC).

**Dépôt :** [TaskLab-Django-Groupe1](https://github.com/grayhawk225-pixel/TaskLab-Django-Groupe1)

## 1. Présentation du projet

TaskLab permet de créer, consulter, modifier et supprimer des tâches. Chaque tâche possède un titre, une description, un statut, une priorité et une date de création. La variante du groupe ajoute le filtrage de la liste selon le statut : `A_FAIRE`, `EN_COURS` ou `TERMINEE`.

Le projet a été réalisé par étapes : définition du modèle et des migrations, vues et formulaires, interface, tests, configuration, puis documentation. Les changements ont été intégrés dans `main` par pull requests.

## 2. Avancement par TP

| TP | Réalisations et état |
|---|---|
| **TP1 — Modèle et CRUD** | Le modèle `Tache`, les migrations, les vues CRUD et l'interface sont intégrés. Les PR de modèle (#6), README (#7), interface (#8 et #10) et vues CRUD (#12) sont fusionnées. La relecture de la PR #6 par Jean-Loïs est enregistrée. |
| **TP2 — Tests** | La PR #11 ajoute les tests du modèle et des opérations de formulaire, création et suppression. Elle est fusionnée. Elle n'a pas de review visible dans le dépôt principal. |
| **TP3 — Configuration et documentation** | La PR #13 ajoute l'architecture, l'installation, la configuration et les exclusions `.env`, `.venv` et `db.sqlite3`. Elle est fusionnée. Le tag `v1.0.0` pointe toutefois vers `69d5fae`, avant la fusion de la PR #13 (`f056656`). Cet ordre est à signaler dans le rendu. |
| **TP4 — Formulaire, filtre et non-régression** | La PR #14 ajoute le filtre par statut et la PR #15 améliore le formulaire et sa validation. Les tests de filtre et de non-régression sont intégrés par la PR #16. Les trois PR sont fusionnées et leurs contrôles CI sont verts. L'issue #9 est fermée après le correctif du titre. |
| **TP5 — Bilan et suivi** | Le présent bilan constitue la contribution documentaire de David. Le lien du tableau Trello reste à intégrer : son URL n'est pas publiée dans les fichiers ou discussions GitHub consultés et le tableau n'est pas accessible dans la session Trello actuelle. |

## 3. Contributions de l'équipe

| Membre | Contributions intégrées | Suivi restant indiqué par l'équipe |
|---|---|---|
| **Moïse** | Modèle et migration (#6); tags et releases `v1.0.0` et `v1.1.0`. | Vérifier l'ordre du tag `v1.0.0` par rapport à la PR #13; maintenir le suivi Trello et les six issues de TP5. |
| **Éloge** | Formulaire et validation du titre (#15); review de la PR filtre #14. | Mettre à jour le suivi Trello et relire la partie formulaire du bilan. |
| **Christ-Evrard** | Vues CRUD (#12) et filtre par statut (#14). | Mettre à jour le suivi Trello et relire la partie maintenance du bilan. |
| **Mohamed Dia** | Interface (#8, #10); issue anomalie #9, fermée après correction. | Relire la partie interface du bilan. |
| **Jean-Loïs** | README (#7), tests TP2 (#11), review de la PR modèle #6 et tests TP4 (#16). | Relire et approuver la PR du bilan après vérification de la CI. |
| **David Yapi** | README de configuration (#13); documentation du filtre et des versions dans le README. | Finaliser le lien Trello, puis proposer la PR de ce bilan. |

## 4. Versions, qualité et bilan

La version **`v1.0.0`** correspond à la première base stable du projet (TP1 à TP3). La version **`v1.1.0`** ajoute le filtre par statut, la validation du titre dans `TacheForm` et les tests associés. La documentation détaillée du filtre et de cette évolution figure aussi dans le README.

Les PR #6 et #7 ont reçu des reviews approuvées; la PR #14 a également été approuvée avant sa fusion. Le minimum de trois PR relues puis fusionnées est donc visible dans l'historique actuel. La PR #11, elle, n'affiche pas de review dans le dépôt principal. Le workflow Django CI est vert sur les changements TP4. La suite de tests compte huit tests après la PR #16.

Le travail en petites branches et les revues ont permis d'intégrer progressivement les fonctionnalités et leurs tests. Pour le rendu, il reste à ajouter l'URL du tableau Trello et à expliquer le décalage entre la création du tag `v1.0.0` et la fusion du README de configuration.

**Tableau Trello du groupe :** URL à intégrer dès que le lien du tableau de Moïse est accessible.
