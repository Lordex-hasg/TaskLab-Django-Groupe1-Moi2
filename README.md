# TaskLab TWIN2 — Groupe 1

Application web Django 5.2 de gestion de tâches réalisée dans le cadre du TP fil rouge de Génie Logiciel (Chapitres VIII à XII).

- **Dépôt GitHub** : `https://github.com/grayhawk225-pixel/TaskLab-Django-Groupe1`
- **Variante Groupe 1** : Filtre des tâches par statut (`?statut=EN_COURS`)

---

## Équipe du Groupe 1 et répartition

| Membre | Rôle | Branche | Compte GitHub |
| :--- | :--- | :--- | :--- |
| Moïse | Modèle, migrations et tags (`v1.0.0`, `v1.1.0`) | `moise-modele` | `grayhawk225-pixel` |
| Éloge | Formulaire `TacheForm` et maintenance corrective | `eloge-formulaire` | `goorebidjeaneloge-ship-it` |
| Christ-Evrard | Vues CRUD et filtre par statut | `christ-evrard-vue` | `kocevra001-alt` |
| Mohamed Dia | Interface, templates et issue d'anomalie | `mohamed-dia-interface` | `MOHAMED-DIA-IT` |
| Jean-Lois | Tests unitaires et qualité | `jean-lois-tests` | `Lordex-hasg` |
| David Yapi | Documentation (`README.md`) et bilan final | `david-yapi-documentation` | `yapimagnejohanlouisdavid-oss` |

---

## Architecture du projet

```text
TaskLab-Django-Groupe1/
├── .github/
│   └── workflows/
│       └── tests.yml          # Workflow GitHub Actions ("Django CI", Python 3.12)
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py            # Configuration Django (variables lues via os.getenv)
│   ├── urls.py                # Routes principales (/ et /admin/)
│   └── wsgi.py
├── taches/
│   ├── migrations/            # Migrations de la base de données
│   ├── __init__.py
│   ├── admin.py               # Enregistrement du modèle Tache dans Django Admin
│   ├── apps.py
│   ├── forms.py               # Formulaire TacheForm et validations métier
│   ├── models.py              # Modèle Tache (titre, description, statut, priorite, date_creation)
│   ├── tests.py               # Suite de tests unitaires et fonctionnels
│   ├── urls.py                # Routes de l'application (liste, création, modification, suppression)
│   └── views.py               # Vues CRUD et filtre par statut
├── templates/
│   ├── base.html              # Gabarit principal et navigation
│   └── taches/
│       ├── form.html          # Formulaire de création / modification
│       └── liste.html         # Liste des tâches et liens de filtre par statut
├── .env.example               # Modèle des variables d'environnement
├── .gitignore                 # Exclusions Git (.env, .venv/, db.sqlite3, etc.)
├── BILAN_FINAL.md             # Bilan final du projet (TP 5)
├── manage.py
├── README.md
└── requirements.txt           # Dépendances Python (Django>=5.2,<6.0)
```

---

## Installation locale (pas à pas)

1. **Cloner le dépôt**
   ```bash
   git clone https://github.com/grayhawk225-pixel/TaskLab-Django-Groupe1.git
   cd TaskLab-Django-Groupe1
   ```

2. **Créer et activer l'environnement virtuel (hors Git)**
   ```bash
   python -m venv .venv
   ```
   - **Windows PowerShell** :
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS** :
     ```bash
     source .venv/bin/activate
     ```

3. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurer les variables d'environnement (optionnel en local)**
   Copier `.env.example` vers `.env` pour conserver une trace locale de la configuration :
   ```bash
   cp .env.example .env
   ```
   > **Important :** `config/settings.py` lit les variables directement via `os.getenv()` (sans `python-dotenv`). En développement local, des valeurs par défaut sont appliquées si les variables ne sont pas exportées dans le terminal. Pour utiliser des valeurs personnalisées, exportez-les dans votre session terminal avant de lancer `manage.py`.

5. **Vérifier le projet, appliquer les migrations et lancer les tests**
   ```bash
   python manage.py check
   python manage.py migrate
   python manage.py test
   ```

6. **Démarrer le serveur de développement**
   ```bash
   python manage.py runserver
   ```
   - Application : `http://127.0.0.1:8000/`
   - Administration Django : `http://127.0.0.1:8000/admin/` (créer un superutilisateur avec `python manage.py createsuperuser` si nécessaire).

---

## Variables de configuration (`.env.example`)

Le fichier `config/settings.py` utilise `os.getenv()` pour charger les paramètres suivants :

| Variable | Valeur dans `.env.example` | Rôle dans `config/settings.py` |
| :--- | :--- | :--- |
| `DEBUG` | `True` | Active ou désactive le mode débogage (`os.getenv("DEBUG", "True").lower() == "true"`). Doit valoir `False` en production. |
| `SECRET_KEY` | `replace-me-with-a-long-random-secret` | Clé secrète cryptographique de Django (`os.getenv("SECRET_KEY", "dev-only-change-this-key")`). Ne jamais publier la clé de production. |
| `ALLOWED_HOSTS` | `127.0.0.1,localhost` | Liste des noms d'hôtes autorisés, séparés par des virgules (`os.getenv("ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")`). |

---

## Gestion de configuration : justification du `.gitignore`

Les fichiers suivants sont volontairement exclus du suivi Git dans `.gitignore` :

- **`.env`** : contient les variables sensibles et secrets locaux (notamment `SECRET_KEY` et les paramètres propres à chaque environnement). Le versionner exposerait des informations confidentielles dans l'historique public.
- **`.venv/` et `venv/`** : contiennent l'environnement virtuel Python et les paquets installés, qui sont volumineux et liés au système d'exploitation local. L'environnement est reproductible à tout moment via `requirements.txt`.
- **`db.sqlite3`** : base de données binaire locale qui contient des données de test personnelles et provoque des conflits Git insolubles en travail collaboratif. La structure de la base est versionnée proprement grâce aux fichiers de migrations Django (`taches/migrations/`).

---

## Filtrer les tâches par statut

La page d'accueil affiche les tâches de la plus récente à la plus ancienne. Le filtre se sélectionne depuis les liens en haut de la liste ou en ajoutant le paramètre `statut` à l'URL :

| Statut | URL locale |
| :--- | :--- |
| Toutes les tâches | `http://127.0.0.1:8000/` |
| À faire | `http://127.0.0.1:8000/?statut=A_FAIRE` |
| En cours | `http://127.0.0.1:8000/?statut=EN_COURS` |
| Terminée | `http://127.0.0.1:8000/?statut=TERMINEE` |

Les valeurs acceptées correspondent aux codes de statut du modèle `Tache`. Un statut valide limite la liste aux tâches correspondantes; le lien **Toutes** retire le filtre. Si le paramètre est absent ou si sa valeur n'est pas reconnue, toutes les tâches sont affichées. Le filtre actif apparaît comme texte dans la barre de navigation. Si aucun résultat ne correspond, la page affiche « Aucune tâche. ».

## Évolution des versions

| Version | Évolution |
| :--- | :--- |
| `v1.0.0` | Première version stable de TaskLab (base du projet, TP 1 à TP 3). |
| `v1.1.0` | Évolution fonctionnelle : filtre de la liste par statut (`A_FAIRE`, `EN_COURS`, `TERMINEE`), validation du titre dans `TacheForm` et tests de non-régression associés. |

La version `v1.1.0` s'appuie sur la base `v1.0.0` et ajoute ces améliorations sans changer le principe des opérations CRUD.
