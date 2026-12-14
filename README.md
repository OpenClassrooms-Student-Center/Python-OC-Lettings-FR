## Résumé

Site web d'Orange County Lettings

## Développement local

### Prérequis

- Compte GitHub avec accès en lecture à ce repository
- Git CLI
- SQLite3 CLI
- Interpréteur Python, version 3.6 ou supérieure

Dans le reste de la documentation sur le développement local, il est supposé que la commande `python` de votre OS shell exécute l'interpréteur Python ci-dessus (à moins qu'un environnement virtuel ne soit activé).

### macOS / Linux

#### Cloner le repository

- `cd /path/to/put/project/in`
- `git clone https://github.com/OpenClassrooms-Student-Center/Python-OC-Lettings-FR.git`

#### Créer l'environnement virtuel

- `cd /path/to/Python-OC-Lettings-FR`
- `python -m venv venv`
- `apt-get install python3-venv` (Si l'étape précédente comporte des erreurs avec un paquet non trouvé sur Ubuntu)
- Activer l'environnement `source venv/bin/activate`
- Confirmer que la commande `python` exécute l'interpréteur Python dans l'environnement virtuel
`which python`
- Confirmer que la version de l'interpréteur Python est la version 3.6 ou supérieure `python --version`
- Confirmer que la commande `pip` exécute l'exécutable pip dans l'environnement virtuel, `which pip`
- Pour désactiver l'environnement, `deactivate`

#### Configurer les variables d'environnement

Les secrets et les réglages qui dépendent de la machine ne sont pas écrits dans le code : ils sont lus dans un fichier `.env` à la racine du projet. Ce fichier n'est jamais commité (il est dans le `.gitignore`).

- `cd /path/to/Python-OC-Lettings-FR`
- Copier le modèle : `cp .env.example .env`
- Générer une clé secrète et la coller dans `SECRET_KEY` :
  `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`
- Compléter les autres variables :

| Variable | Rôle | Exemple en local |
|---|---|---|
| `SECRET_KEY` | Clé secrète Django (obligatoire) | valeur générée ci-dessus |
| `DEBUG` | Mode debug : `True` en local, `False` en production | `True` |
| `ALLOWED_HOSTS` | Noms de domaine autorisés, séparés par des virgules | `localhost,127.0.0.1` |
| `SENTRY_DSN` | DSN du projet Sentry. Vide : Sentry est désactivé | voir « Sentry et logs » |
| `LOG_LEVEL` | Niveau minimal des logs affichés dans la console | `INFO` |

#### Exécuter le site

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `pip install --requirement requirements.txt`
- `python manage.py runserver`
- Aller sur `http://localhost:8000` dans un navigateur.
- Confirmer que le site fonctionne et qu'il est possible de naviguer (vous devriez voir plusieurs profils et locations).

#### Sentry et logs

L'application envoie ses erreurs et ses logs à [Sentry](https://sentry.io).

Configuration :

- Créer un compte sur sentry.io, puis un projet de plateforme **Django** (produits « Error monitoring » et « Logging »).
- Récupérer le DSN du projet (*Settings > Projects > nom du projet > Client Keys (DSN)*) et le coller dans la variable `SENTRY_DSN` du fichier `.env`.
- Relancer le serveur.

Fonctionnement :

- Les exceptions non gérées (erreurs 500) remontent automatiquement dans *Issues*.
- Les logs de niveau `INFO` et plus sont envoyés dans *Explore > Logs* et joints comme contexte aux erreurs.
- Les logs de niveau `ERROR` et plus créent en plus une issue dans *Issues*.
- Les logs s'affichent aussi dans le terminal du serveur, à partir du niveau défini par `LOG_LEVEL`.
- Sentry est désactivé si `SENTRY_DSN` est vide, et pendant l'exécution des tests.
- L'environnement est `development` si `DEBUG=True`, `production` sinon.

Vérifier que Sentry reçoit bien les événements :

- `python manage.py shell -c "import logging; logging.getLogger('test').error('Test Sentry')"`
- Le message doit apparaître dans *Issues* sur sentry.io après quelques secondes.

#### Linting

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `flake8`

#### Tests unitaires

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `pytest`

#### Base de données

- `cd /path/to/Python-OC-Lettings-FR`
- Ouvrir une session shell `sqlite3`
- Se connecter à la base de données `.open oc-lettings-site.sqlite3`
- Afficher les tables dans la base de données `.tables`
- Afficher les colonnes dans le tableau des profils, `pragma table_info(oc_lettings_site_profile);`
- Lancer une requête sur la table des profils, `select user_id, favorite_city from
  oc_lettings_site_profile where favorite_city like 'B%';`
- `.quit` pour quitter

#### Panel d'administration

- Aller sur `http://localhost:8000/admin`
- Connectez-vous avec l'utilisateur `admin`, mot de passe `Abc1234!`

### Windows

Utilisation de PowerShell, comme ci-dessus sauf :

- Pour activer l'environnement virtuel, `.\venv\Scripts\Activate.ps1` 
- Remplacer `which <my-command>` par `(Get-Command <my-command>).Path`
- Pour créer le fichier `.env`, `Copy-Item .env.example .env`
