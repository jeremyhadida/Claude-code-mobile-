# Tableau de bord Analytics — Trailers

Un tableau de bord simple pour suivre les performances de vos trailers de films.

## Installation (une seule fois)

```bash
pip install -r requirements.txt
```

## Lancement

```bash
python app.py
```

Puis ouvrez votre navigateur sur **http://localhost:5000**

## Structure du projet

```
Claude-code-mobile-/
├── app.py              ← Le cerveau (Python/Flask)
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
