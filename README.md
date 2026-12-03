# Tableau de bord Analytics — Trailers

Un tableau de bord simple pour suivre les performances de vos trailers de films.

## Installation (une seule fois)

```bash
pip install -r requirements.txt
```

## Lancement

```bash
./run.sh          # utilise Doppler s'il est configuré, sinon le .env local
```

## Gestion des secrets

Règle d'or : **aucun secret dans Git, aucun secret de production à portée de Claude Code.**

### Option recommandée : Doppler

Installation et configuration (une fois par machine) :

```bash
# 1. Installer la CLI : https://docs.doppler.com/docs/install-cli
doppler login
doppler setup                 # lit doppler.yaml → projet trailers-dashboard, config dev
```

Ajouter ou modifier un secret :

```bash
doppler secrets set FLASK_SECRET_KEY        # la valeur est demandée sans s'afficher
```

Lancer l'app : `./run.sh` (ou `doppler run -- python app.py`). Les secrets sont injectés en mémoire, sans fichier `.env` sur le disque.

### Config dédiée à Claude Code (agent)

À faire par un humain, jamais par l'agent :

1. Dans Doppler, créer une config `dev_agent_claude` (branche de `dev`) contenant **uniquement** les secrets dont l'agent a besoin, et jamais de clés de production.
2. Créer un service token en lecture seule avec une date d'expiration, limité à ce dossier :
   ```bash
   doppler configure set token <TOKEN> --scope .
   ```
3. Lancer l'agent via Doppler : `doppler run -- claude`

Le fichier `.claude/settings.json` empêche aussi Claude Code de lire `.env*`, les clés `*.pem`/`*.key` et d'afficher les secrets via `doppler secrets get`, `printenv` ou `env`.

### Sans Doppler (dépannage local)

```bash
cp .env.example .env   # puis remplir les valeurs
python app.py
```

`.env` est ignoré par Git (voir `.gitignore`). Seul `.env.example`, sans valeurs, est versionné.
Pour ajouter un nouveau secret : ajoutez son **nom** dans `.env.example` et sa **valeur** dans Doppler.

Puis ouvrez votre navigateur sur **http://localhost:5000**

## Structure du projet

```
Claude-code-mobile-/
├── app.py              ← Le cerveau (Python/Flask)
├── run.sh              ← Lancement (Doppler ou .env)
├── .env.example        ← Liste des variables attendues (sans valeurs)
├── doppler.yaml        ← Projet/config Doppler (aucun secret)
├── .claude/settings.json ← Interdit à Claude Code de lire les secrets
├── trailers.json       ← Vos données (modifiables)
├── requirements.txt    ← Les bibliothèques nécessaires
└── templates/
    └── dashboard.html  ← L'interface visuelle
```

## Ajouter un trailer

Ouvrez `trailers.json` et ajoutez un bloc comme ceci :

```json
{
  "id": 7,
  "titre": "Mon Film — Trailer",
  "plateforme": "YouTube",
  "vues": 5000000,
  "likes": 200000,
  "commentaires": 10000,
  "date_publication": "2024-01-01"
}
```

Relancez `python app.py` et c'est à jour !
