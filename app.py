# ============================================================
# TABLEAU DE BORD ANALYTICS - TRAILERS
# ============================================================
# Pour lancer : python app.py
# Puis ouvrez votre navigateur sur : http://localhost:5000
# ============================================================

from flask import Flask, render_template, jsonify
import json
import os
import secrets

# --- Secrets & configuration ---
# Priorité : variables injectées par Doppler (`doppler run`) > fichier .env local.
# load_dotenv n'écrase jamais une variable déjà définie.
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

app = Flask(__name__)

secret_key = os.environ.get("FLASK_SECRET_KEY")
if not secret_key:
    # Clé temporaire : suffisante en local, mais les sessions sont perdues au redémarrage.
    secret_key = secrets.token_hex(32)
    print("⚠️  FLASK_SECRET_KEY absente : clé temporaire générée (voir .env.example).")
app.config["SECRET_KEY"] = secret_key

DEBUG = os.environ.get("FLASK_DEBUG", "0") == "1"
PORT = int(os.environ.get("PORT", "5000"))

# --- Chargement des données ---
def charger_donnees():
    """Lit les données depuis le fichier trailers.json"""
    chemin = os.path.join(os.path.dirname(__file__), "trailers.json")
    with open(chemin, "r", encoding="utf-8") as f:
        return json.load(f)

# --- Page principale (le tableau de bord) ---
@app.route("/")
def tableau_de_bord():
    donnees = charger_donnees()
    trailers = donnees["trailers"]

    # Calcul des statistiques globales
    total_vues       = sum(t["vues"]  for t in trailers)
    total_likes      = sum(t["likes"] for t in trailers)
    total_commentaires = sum(t["commentaires"] for t in trailers)
    meilleur_trailer = max(trailers, key=lambda t: t["vues"])

    stats = {
        "total_vues":          total_vues,
        "total_likes":         total_likes,
        "total_commentaires":  total_commentaires,
        "meilleur_trailer":    meilleur_trailer["titre"],
        "nombre_trailers":     len(trailers),
    }

    return render_template("dashboard.html", trailers=trailers, stats=stats)

# --- API : données en JSON (pour les graphiques) ---
@app.route("/api/trailers")
def api_trailers():
    donnees = charger_donnees()
    return jsonify(donnees["trailers"])

# --- Lancement de l'application ---
if __name__ == "__main__":
    print("=" * 50)
    print("  Tableau de bord lancé !")
    print(f"  Ouvrez : http://localhost:{PORT}")
    print("=" * 50)
    app.run(debug=DEBUG, port=PORT)
