# Guide de Déploiement - Application Django

Pour déployer cette application gratuitement, deux plateformes sont recommandées : **PythonAnywhere** (spécifique Python/Django) ou **Render** (plus moderne, compatible Docker/Git).

## Option 1 : PythonAnywhere (Recommandé pour débuter)
C'est la solution la plus simple pour un projet Django classique sans conteneurisation.

### Étapes :
1.  **Créer un compte** sur [pythonanywhere.com](https://www.pythonanywhere.com/).
2.  **Uploader le code** :
    - Via l'onglet "Files" (zip du projet) ou via git clone dans la console Bash.
3.  **Configurer l'environnement virtuel** :
    ```bash
    mkvirtualenv monenv --python=/usr/bin/python3.10
    pip install -r requirements.txt
    ```
4.  **Configurer la Web App** :
    - Dans l'onglet "Web", créer une nouvelle app "Manual Configuration".
    - Pointer le "Source code" vers le dossier contenant `manage.py`.
    - Editer le fichier WSGI (lien dans l'onglet Web) pour pointer vers votre projet :
        ```python
        import os
        import sys
        path = '/home/votreusername/projet_soutenace/devis'
        if path not in sys.path:
            sys.path.append(path)
        os.environ['DJANGO_SETTINGS_MODULE'] = 'devis.settings'
        from django.core.wsgi import get_wsgi_application
        application = get_wsgi_application()
        ```
5.  **Base de données** :
    - PythonAnywhere gratuit utilise SQLite (fichier `db.sqlite3`) par défaut, ce qui est compatible avec votre configuration actuelle.
6.  **Fichiers statiques** :
    - Dans l'onglet Web, section "Static Files", ajouter :
        - URL: `/static/`
        - Path: `/home/votreusername/projet_soutenace/devis/static`

## Option 2 : Render (Moderne & Automatisé)
Nécessite que le projet soit sur GitHub/GitLab.

### Pré-requis dans le code :
1.  Créer un fichier `build.sh` à la racine :
    ```bash
    #!/usr/bin/env bash
    exit on error
    set -o errexit
    
    pip install -r requirements.txt
    python manage.py collectstatic --no-input
    python manage.py migrate
    ```
2.  Installer `gunicorn` : `pip install gunicorn` et l'ajouter au `requirements.txt`.
3.  Mettre à jour `ALLOWED_HOSTS` dans `settings.py` pour accepter `.onrender.com`.

### Étapes sur Render.com :
1.  Créer un "New Web Service".
2.  Connecter le repo GitHub.
3.  Settings :
    - **Runtime**: Python 3
    - **Build Command**: `./build.sh`
    - **Start Command**: `gunicorn devis.wsgi:application`
4.  Choisir le plan "Free".

## Comparaison
| Critère | PythonAnywhere | Render |
|---------|---------------|--------|
| **Gratuit** | Oui (limité) | Oui |
| **Simplicité** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Base de Données** | SQLite (par défaut) | PostgreSQL (éphémère en gratuit) |
| **Hébergement** | Serveur classique | Conteneur |
