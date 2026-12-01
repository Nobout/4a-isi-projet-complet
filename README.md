# Pol-eat-heck — Projet complet

## Dépôts du projet

* Repo de la db : https://github.com/Nobout/4a-isi-projet-db
* Repo du back : https://github.com/merveilleKM/4a-isi-projet-back
* Repo du front : https://github.com/LDylanGit/4a-isi-projet-front

---

## Installation et lancement

### 1. Prérequis
Cloner ou télécharger les trois dépôts dans un même dossier parent afin d'avoir l'arborescence suivante :

```text
├── 4a-isi-projet-back/
├── 4a-isi-projet-db/
└── 4a-isi-projet-front/
```

### 2. Installation (à faire une seule fois)
Ouvrir un terminal et se placer dans le dossier du back-end :

```powershell
cd "4a-isi-projet-back"
```

Créer l'environnement virtuel Python, l'activer et installer les dépendances :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

*(Sous Linux ou Git Bash, remplacer l'activation par `source .venv/Scripts/activate`.)*

### 3. Lancer l'application
À chaque lancement du projet, activer l'environnement virtuel dans `4a-isi-projet-back` puis démarrer le serveur FastAPI :

```powershell
.\.venv\Scripts\Activate.ps1
fastapi dev app/main.py
```

L'application est ensuite accessible sur `http://127.0.0.1:8000` (et la documentation de l'API sur `http://127.0.0.1:8000/docs`).